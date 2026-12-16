# Gestione dei server

from database import connetti
import ipaddress

# Aggiungere un nuovo server
def aggiungi_server(nome: str, ip: str, sistema: str, stato: str) -> None:
    """Aggiungi un server al database."""

    # Controllo dei dati
    nome = nome.strip()
    if not nome:
        raise ValueError("Il nome del server non può essere vuoto.")

    if not ip.strip():
        raise ValueError("L'indirizzo IP non può essere vuoto.")

    # Controllo del formato dell'indirizzo IP
    try:
        ip = str(ipaddress.ip_address(ip.strip()))
    except ValueError:
        raise ValueError("Indirizzo IP non valido.")

    if not sistema.strip():
        raise ValueError("Il sistema operativo non può essere vuoto.")

    if not stato.strip():
        raise ValueError("Lo stato non può essere vuoto.")

    connessione = connetti()
    cursore = connessione.cursor()

    # Controllo indirizzo IP duplicato
    cursore.execute("SELECT id FROM server WHERE ip = ?", (ip,))

    if cursore.fetchall():
        connessione.close()
        raise ValueError("Indirizzo IP già registrato.")

    # Inserimento del server
    cursore.execute(
        "INSERT INTO server (nome, ip, sistema, stato) VALUES (?, ?, ?, ?)",
        (nome, ip, sistema, stato)
    )

    connessione.commit()
    connessione.close()

# Visualizza tutti i server
def mostra_server() -> list:
    """Restituisce tutti i server."""
    connessione = connetti()
    cursore = connessione.cursor()
    cursore.execute("SELECT * FROM server")
    server = cursore.fetchall()
    connessione.close()
    return server

# Modifica di un server
def modifica_server(id: int, nome: str, ip: str, sistema: str, stato: str) -> None:
    """Modifica i dati di un server."""

    # Controllo dei dati
    nome = nome.strip()
    if not nome:
        raise ValueError("Il nome del server non può essere vuoto.")

    if not ip.strip():
        raise ValueError("L'indirizzo IP non può essere vuoto.")

    # Controllo del formato dell'indirizzo IP
    try:
        ip = str(ipaddress.ip_address(ip.strip()))
    except ValueError:
        raise ValueError("Indirizzo IP non valido.")

    if not sistema.strip():
        raise ValueError("Il sistema operativo non può essere vuoto.")

    if not stato.strip():
        raise ValueError("Lo stato non può essere vuoto.")

    connessione = connetti()
    cursore = connessione.cursor()

    # Controllo esistenza del server
    cursore.execute("SELECT id FROM server WHERE id = ?", (id,))

    if not cursore.fetchall():
        connessione.close()
        raise ValueError("Server non trovato.")

    # Controllo indirizzo IP duplicato
    cursore.execute(
        "SELECT id FROM server WHERE ip = ? AND id != ?",
        (ip, id)
    )

    if cursore.fetchall():
        connessione.close()
        raise ValueError("Indirizzo IP già registrato.")

    # Aggiornamento del server
    cursore.execute(
        "UPDATE server SET nome = ?, ip = ?, sistema = ?, stato = ? WHERE id = ?",
        (nome, ip, sistema, stato, id)
    )

    connessione.commit()
    connessione.close()

# Eliminazione di un server
def elimina_server(id: int) -> None:
    """Elimina un server dal database."""
    connessione = connetti()
    cursore = connessione.cursor()

    # Controllo esistenza del server
    cursore.execute("SELECT id FROM server WHERE id = ?", (id,))

    if not cursore.fetchall():
        connessione.close()
        raise ValueError("Server non trovato.")

    # Eliminazione del server
    cursore.execute("DELETE FROM server WHERE id = ?", (id,))
    connessione.commit()
    connessione.close()

# Ricerca di un server
def cerca_server(nome: str) -> list:
    """Cerca un server tramite nome."""

    # Controllo del nome
    nome = nome.strip()

    if not nome:
        raise ValueError("Il nome del server non può essere vuoto.")

    connessione = connetti()
    cursore = connessione.cursor()

    # Ricerca del server
    cursore.execute("SELECT * FROM server WHERE nome = ?", (nome,))

    server = cursore.fetchall()
    connessione.close()
    return server

def modifica_stato_server(id: int, stato: str) -> None:
    """Modifica esclusivamente lo stato di un server."""
    if not stato.strip():
        raise ValueError("Lo stato non può essere vuoto.")
    connessione = connetti()
    cursore = connessione.cursor()
    cursore.execute("SELECT id FROM server WHERE id = ?",(id,))
    if not cursore.fetchall():
        connessione.close()
        raise ValueError("Server non trovato.")
    cursore.execute("UPDATE server SET stato = ? WHERE id = ?", (stato, id))
    connessione.commit()
    connessione.close()

def modifica_ip_server(id: int, ip:str) -> None:
    """Modifica l'indirizzo IP di un server."""
    if not ip.strip():
        raise ValueError("L'indirizzo IP non può essere vuoto.")
    try:
        ip = str(ipaddress.ip_address(ip.strip()))
    except ValueError:
        raise ValueError("Indirizzo IP non valido.")
    connessione = connetti()
    cursore = connessione.cursor()

    cursore.execute("SELECT id FROM server WHERE id = ?", (id,))
    if not cursore.fetchall():
        connessione.close()
        raise ValueError("Server non trovato.")

    cursore.execute("SELECT id FROM server WHERE ip = ? AND id != ?", (ip, id))
    if cursore.fetchall():
        connessione.close()
        raise ValueError("Indirizzo IP già registrato.")

    cursore.execute("Update server SET ip = ? WHERE id = ?", (ip, id))
    connessione.commit()
    connessione.close()
