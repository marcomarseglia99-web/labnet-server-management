# Dati e accesso degli utenti

from database import connetti
from werkzeug.security import generate_password_hash, check_password_hash

def aggiungi_utente(username: str, email: str, password: str, ruolo_id: int) -> None:
    """Aggiungi un nuovo utente."""
    username = username.strip()
    if not username:
        raise ValueError("Lo username non può essere vuoto.")

    email = email.strip().lower()
    if "@" not in email:
        raise ValueError("Email non valida.")

    if not password.strip():
        raise ValueError("La password non può essere vuota.")

    password = generate_password_hash(password)
    connessione = connetti()
    cursore = connessione.cursor()

    cursore.execute("SELECT id FROM ruoli WHERE id = ?", (ruolo_id,))
    if not cursore.fetchall():
        connessione.close()
        raise ValueError("Ruolo non valido.")

    cursore.execute("SELECT id FROM utenti WHERE email = ?", (email,))
    if cursore.fetchall():
        connessione.close()
        raise ValueError("Email già registrata.")

    cursore.execute(
        "INSERT INTO utenti (username, email, password, ruolo_id) VALUES (?, ?, ?, ?)",
        (username, email, password, ruolo_id)
    )
    connessione.commit()
    connessione.close()

def accedi(email: str, password: str) -> tuple | None:
    """Verifica i dati di accesso."""
    email = email.strip().lower()
    connessione = connetti()
    cursore = connessione.cursor()

    cursore.execute("SELECT * FROM utenti WHERE email = ?", (email,))
    utente = cursore.fetchall()
    connessione.close()

    if utente:
        if check_password_hash(utente[0][3], password):
            return utente[0]

    return None

def mostra_utenti() -> list:
    """Restituisce gli utenti registrati."""
    connessione = connetti()
    cursore = connessione.cursor()
    cursore.execute("SELECT id, username, email, ruolo_id FROM utenti")
    utenti = cursore.fetchall()
    connessione.close()
    return utenti

def modifica_utente(id: int, username: str, email: str, ruolo_id: int) -> None:
    """Modifica i dati di un utente."""
    username = username.strip()
    if not username:
        raise ValueError("Lo username non può essere vuoto.")

    email = email.strip().lower()
    if "@" not in email:
        raise ValueError("Email non valida.")

    connessione = connetti()
    cursore = connessione.cursor()

    cursore.execute("SELECT id FROM utenti WHERE id = ?", (id,))
    if not cursore.fetchall():
        connessione.close()
        raise ValueError("Utente non trovato.")

    cursore.execute("SELECT id FROM ruoli WHERE id = ?", (ruolo_id,))
    if not cursore.fetchall():
        connessione.close()
        raise ValueError("Ruolo non valido.")

    cursore.execute(
        "SELECT id FROM utenti WHERE email = ? AND id != ?",
        (email, id)
    )
    if cursore.fetchall():
        connessione.close()
        raise ValueError("Email già registrata.")

    cursore.execute(
        "UPDATE utenti SET username = ?, email = ?, ruolo_id = ? WHERE id = ?",
        (username, email, ruolo_id, id)
    )

    connessione.commit()
    connessione.close()

def elimina_utente(id: int) -> None:
    """Elimina un utente dal database."""
    connessione = connetti()
    cursore = connessione.cursor()

    cursore.execute("SELECT id FROM utenti WHERE id = ?", (id,))
    if not cursore.fetchall():
        connessione.close()
        raise ValueError("Utente non trovato.")

    cursore.execute("DELETE FROM utenti WHERE id = ?", (id,))

    connessione.commit()
    connessione.close()

def cerca_utente(email: str) -> list:
    """Cerca l'utente tramite email."""
    email = email.strip().lower()

    if "@" not in email:
        raise ValueError("Email non valida.")

    connessione = connetti()
    cursore = connessione.cursor()

    cursore.execute(
        "SELECT id, username, email, ruolo_id FROM utenti WHERE email = ?",
        (email,)
    )

    utenti = cursore.fetchall()
    connessione.close()
    return utenti

    

