# Applicazione web del gestionale server informatici

import email

from flask import Flask, render_template, request, redirect, url_for, session, flash, abort
from database import crea_tabelle
import ruoli
from utenti import accedi, aggiungi_utente, mostra_utenti, modifica_utente,elimina_utente, cerca_utente
from ruoli import cerca_ruolo_id, aggiungi_ruolo, mostra_ruoli, modifica_ruolo, elimina_ruolo, cerca_ruolo
from server import aggiungi_server, mostra_server, modifica_server, elimina_server, cerca_server, modifica_stato_server, modifica_ip_server
from audit_log import registra_evento, visualizza_eventi
import sqlite3
import secrets
import os

import utenti

app = Flask(__name__)
app.secret_key = os.getenv("LABNET_SECRET_KEY") or secrets.token_hex(32)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
ruoli_autorizzati = ("admin","user", "tecnico", "sysadmin", "netadmin", "soc_analyst")

@app.before_request
def controlla_richiesta():
    if request.endpoint in ("static", None):
        return

    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(32)

    if request.method == "POST":
        token_inviato = request.form.get("csrf_token", "")
        token_sessione = session["csrf_token"]
        if not secrets.compare_digest(token_inviato.encode(), token_sessione.encode()):
            abort(400)

    if request.endpoint == "login":
        return

    if "utente_id" not in session:
        return redirect(url_for("login"))

    utenti = cerca_utente(session["email"])
    if not utenti or utenti[0][0] != session["utente_id"]:
        session.clear()
        return redirect(url_for("login"))

    ruoli = cerca_ruolo_id(utenti[0][3])
    if not ruoli or ruoli[0][1] not in ruoli_autorizzati:
        session.clear()
        return redirect(url_for("login"))

    session["username"] = utenti[0][1]
    session["ruolo"] = ruoli[0][1]

def verifica_permessi(ruoli_consentiti):
    if session["ruolo"] not in ruoli_consentiti:
        registra_evento(session["username"], session["ruolo"], "ACCESSO WEB", f"Accesso non autorizzato: {request.endpoint}", "Failed")
        abort(403)

@app.errorhandler(sqlite3.Error)
def errore_database(errore):
    app.logger.error("Errore SQLite: %s", errore)
    return render_template("errore.html", codice=500, messaggio="Errore durante l'operazione sul database."), 500

@app.errorhandler(400)
@app.errorhandler(403)
@app.errorhandler(404)
def errore_http(errore):
    messaggi = {400: "Richiesta non valida.", 403: "Accesso non autorizzato.", 404: "Pagina non trovata."}
    return render_template("errore.html", codice=errore.code, messaggio=messaggi[errore.code]), errore.code

@app.route("/login", methods=["GET", "POST"])
def login():
    if "utente_id" in session:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        utente = accedi(email, password)
        if utente is None:
            registra_evento("sconosciuto", "sconosciuto", "LOGIN WEB", "Credenziali non valide", "Failed")
            flash("Email o password non valide.", "errore")
            return redirect(url_for("login"))

        ruoli = cerca_ruolo_id(utente[4])
        if not ruoli:
            registra_evento(utente[1], "sconosciuto", "LOGIN WEB", "Ruolo non valido", "Failed")
            flash("Ruolo non valido. Accesso negato.", "errore")
            return redirect(url_for("login"))

        ruolo = ruoli[0][1]
        if ruolo not in ruoli_autorizzati:
            registra_evento(utente[1], ruolo, "LOGIN WEB", "Ruolo non autorizzato", "Failed")
            flash("Ruolo non autorizzato. Accesso negato.", "errore")
            return redirect(url_for("login"))

        session.clear()
        registra_evento(utente[1], ruolo, "LOGIN WEB", "Accesso riuscito", "Success")
        session["utente_id"] = utente[0]
        session["username"] = utente[1]
        session["email"] = utente[2]
        session["ruolo"] = ruolo
        return redirect(url_for("dashboard"))

    return render_template("login.html")

@app.route("/logout", methods=["POST"])
def logout():
    username = session["username"]
    ruolo = session["ruolo"]
    session.clear()
    registra_evento(username, ruolo, "LOGOUT WEB", "Disconnessione riuscita", "Success")
    return redirect(url_for("login"))

@app.route("/")
def dashboard():
    server = mostra_server()
    totale_server = len(server)
    online, offline, manutenzione = 0, 0, 0
    for elemento in server:
        stato = elemento[4].strip().lower()
        if stato == "online":
            online += 1
        elif stato == "offline":
            offline += 1
        elif stato == "maintenance":
            manutenzione += 1

    altri = totale_server - online - offline - manutenzione
    return render_template("dashboard.html", totale_server=totale_server, online=online, offline=offline, manutenzione=manutenzione, altri=altri)

@app.route("/utenti")
def gestione_utenti():
    verifica_permessi(("admin",))
    email = request.args.get("email", "").strip()
    try:
        if email:
            utenti = cerca_utente(email)
        else:
            utenti = mostra_utenti()
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "GESTIONE UTENTI", str(errore), "Failed")
        flash(str(errore), "errore")
        return redirect(url_for("gestione_utenti"))

    ruoli = mostra_ruoli()
    return render_template("utenti.html", utenti=utenti, ruoli=ruoli, email=email)

@app.route("/utenti/aggiungi", methods=["POST"])
def aggiungi_utente_web():
    verifica_permessi(("admin",))
    try:
        username = request.form.get("username", "")
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        ruolo_id = int(request.form.get("ruolo_id", ""))
        aggiungi_utente(username, email, password, ruolo_id)
        registra_evento(session["username"], session["ruolo"], "CREAZIONE UTENTE", f"Utente creato: {username}", "Success")
        flash("Utente aggiunto con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "CREAZIONE UTENTE", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_utenti"))

@app.route("/utenti/<int:id>/modifica", methods=["POST"])
def modifica_utente_web(id: int):
    verifica_permessi(("admin",))
    try:
        username = request.form.get("username", "")
        email = request.form.get("email", "")
        ruolo_id = int(request.form.get("ruolo_id", ""))
        modifica_utente(id, username, email, ruolo_id)
        registra_evento(session["username"], session["ruolo"], "MODIFICA UTENTE", f"Utente modificato ID: {id}", "Success")
        flash("Utente modificato con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "MODIFICA UTENTE", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_utenti"))

@app.route("/utenti/<int:id>/elimina", methods=["POST"])
def elimina_utente_web(id: int):
    verifica_permessi(("admin",))
    try:
        elimina_utente(id)
        registra_evento(session["username"], session["ruolo"], "ELIMINAZIONE UTENTE", f"Utente eliminato ID: {id}", "Success")
        flash("Utente eliminato con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "ELIMINAZIONE UTENTE", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_utenti"))

@app.route("/ruoli")
def gestione_ruoli():
    verifica_permessi(("admin",))
    nome = request.args.get("nome", "").strip()
    try:
        if nome:
            ruoli = cerca_ruolo(nome)
        else:
            ruoli = mostra_ruoli()
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "GESTIONE RUOLI", str(errore), "Failed")
        flash(str(errore), "errore")
        return redirect(url_for("gestione_ruoli"))

    return render_template("ruoli.html", ruoli=ruoli, nome=nome)

@app.route("/ruoli/aggiungi", methods=["POST"])
def aggiungi_ruolo_web():
    verifica_permessi(("admin",))
    try:
        nome = request.form.get("nome", "")
        aggiungi_ruolo(nome)
        registra_evento(session["username"], session["ruolo"], "CREAZIONE RUOLO", f"Ruolo creato: {nome}", "Success")
        flash("Ruolo aggiunto con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "CREAZIONE RUOLO", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_ruoli"))

@app.route("/ruoli/<int:id>/modifica", methods=["POST"])
def modifica_ruolo_web(id: int):
    verifica_permessi(("admin",))
    try:
        nome = request.form.get("nome", "")
        modifica_ruolo(id, nome)
        registra_evento(session["username"], session["ruolo"], "MODIFICA RUOLO", f"Ruolo modificato ID: {id}", "Success")
        flash("Ruolo modificato con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "MODIFICA RUOLO", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_ruoli"))

@app.route("/ruoli/<int:id>/elimina", methods=["POST"])
def elimina_ruolo_web(id: int):
    verifica_permessi(("admin",))
    try:
        elimina_ruolo(id)
        registra_evento(session["username"], session["ruolo"], "ELIMINAZIONE RUOLO", f"Ruolo eliminato ID: {id}", "Success")
        flash("Ruolo eliminato con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "ELIMINAZIONE RUOLO", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_ruoli"))

@app.route("/server")
def gestione_server():
    nome = request.args.get("nome", "").strip()
    try:
        if nome:
            server = cerca_server(nome)
        else:
            server = mostra_server()
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "GESTIONE SERVER", str(errore), "Failed")
        flash(str(errore), "errore")
        return redirect(url_for("gestione_server"))
    return render_template("server.html", server=server, nome=nome)

@app.route("/server/aggiungi", methods=["POST"])
def aggiungi_server_web():
    verifica_permessi(("admin", "sysadmin"))
    try:
        nome = request.form.get("nome", "")
        ip = request.form.get("ip", "")
        sistema = request.form.get("sistema", "")
        stato = request.form.get("stato", "")
        aggiungi_server(nome, ip, sistema, stato)
        registra_evento(session["username"], session["ruolo"], "CREAZIONE SERVER", f"Server creato: {nome}", "Success")
        flash("Server aggiunto con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "CREAZIONE SERVER", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_server"))

@app.route("/server/<int:id>/modifica", methods=["POST"])
def modifica_server_web(id: int):
    verifica_permessi(("admin", "sysadmin"))
    try:
        nome = request.form.get("nome", "")
        ip = request.form.get("ip", "")
        sistema = request.form.get("sistema", "")
        stato = request.form.get("stato", "")
        modifica_server(id, nome, ip, sistema, stato)
        registra_evento(session["username"], session["ruolo"], "MODIFICA SERVER", f"Server modificato ID: {id}", "Success")
        flash("Server modificato con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "MODIFICA SERVER", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_server"))

@app.route("/server/<int:id>/elimina", methods=["POST"])
def elimina_server_web(id: int):
    verifica_permessi(("admin", "sysadmin"))
    try:
        elimina_server(id)
        registra_evento(session["username"], session["ruolo"], "ELIMINAZIONE SERVER", f"Server eliminato ID: {id}", "Success")
        flash("Server eliminato con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "ELIMINAZIONE SERVER", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_server"))

@app.route("/server/<int:id>/stato", methods=["POST"])
def modifica_stato_server_web(id: int):
    verifica_permessi(("admin", "sysadmin", "tecnico"))
    try:
        stato = request.form.get("stato", "")
        modifica_stato_server(id, stato)
        registra_evento(session["username"], session["ruolo"], "MODIFICA STATO SERVER", f"Server ID: {id} - Nuovo stato: {stato}", "Success")
        flash("Stato del server modificato con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "MODIFICA STATO SERVER", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_server"))

@app.route("/server/<int:id>/ip", methods=["POST"])
def modifica_ip_server_web(id: int):
    verifica_permessi(("admin", "sysadmin", "netadmin"))
    try:
        ip = request.form.get("ip", "")
        modifica_ip_server(id, ip)
        registra_evento(session["username"], session["ruolo"], "MODIFICA IP SERVER", f"Server ID: {id} - Nuovo IP: {ip}", "Success")
        flash("Indirizzo IP modificato con successo.", "successo")
    except ValueError as errore:
        registra_evento(session["username"], session["ruolo"], "MODIFICA IP SERVER", str(errore), "Failed")
        flash(str(errore), "errore")
    return redirect(url_for("gestione_server"))

@app.route("/audit-log")
def gestione_audit_log():
    verifica_permessi(("admin", "sysadmin", "netadmin", "soc_analyst"))
    try:
        eventi = visualizza_eventi()
        registra_evento(session["username"], session["ruolo"], "CONSULTAZIONE AUDIT LOG", "Registro attività consultato", "Success")
        return render_template("audit_log.html", eventi=eventi)
    except Exception as errore:
        registra_evento(session["username"], session["ruolo"], "CONSULTAZIONE AUDIT LOG", str(errore), "Failed")
        flash(str(errore), "errore")
        return redirect(url_for("dashboard"))

if __name__ == "__main__":
    crea_tabelle()
    app.run()
