# Registrazione e consultazione delle attività del gestionale

from database import connetti
from datetime import datetime, timezone

def registra_evento(utente: str, ruolo: str, azione: str, dettagli: str, esito: str) -> None:
    data_ora = datetime.now(timezone.utc).isoformat()
    connessione = connetti()
    cursore = connessione.cursor()
    cursore.execute("""
        INSERT INTO audit_log (utente, ruolo, azione, dettagli, esito, data_ora)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (utente, ruolo, azione, dettagli, esito, data_ora))
    connessione.commit()
    connessione.close()

def visualizza_eventi() -> list:
    connessione = connetti()
    cursore = connessione.cursor()
    cursore.execute("SELECT * FROM audit_log ORDER BY id DESC")
    eventi = cursore.fetchall()
    connessione.close()
    return eventi
