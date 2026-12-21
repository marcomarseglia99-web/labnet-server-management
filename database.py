# Creazione e gestione del database

import sqlite3
from pathlib import Path

percorso = Path(__file__).resolve().parent / "archivio_server.db"

def connetti() -> sqlite3.Connection:
    """Connessione al database."""
    connessione = sqlite3.connect(percorso)
    connessione.execute("PRAGMA foreign_keys = ON")
    return connessione

def crea_tabelle() -> None:
    """Crea le tabelle del database."""
    connessione = connetti()
    cursore = connessione.cursor()

    # Creazione tabella ruoli
    cursore.execute("""
        CREATE TABLE IF NOT EXISTS ruoli (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL UNIQUE
        )
    """)

    # Creazione tabella utenti
    cursore.execute("""
        CREATE TABLE IF NOT EXISTS utenti (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            ruolo_id INTEGER NOT NULL,
            FOREIGN KEY (ruolo_id) REFERENCES ruoli(id)
        )
    """)

    # Creazione tabella server
    cursore.execute("""
        CREATE TABLE IF NOT EXISTS server (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            ip TEXT NOT NULL UNIQUE,
            sistema TEXT NOT NULL,
            stato TEXT NOT NULL
        )
    """)

    # Creazione tabella audit_log
    cursore.execute("""
        CREATE TABLE IF NOT EXISTS audit_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            utente TEXT NOT NULL,
            ruolo TEXT NOT NULL,
            azione TEXT NOT NULL,
            dettagli TEXT NOT NULL,
            esito TEXT NOT NULL,
            data_ora TEXT NOT NULL
        )
    """)
    # INSERIMENTO RUOLI
    cursore.execute("INSERT OR IGNORE INTO ruoli (nome) VALUES (?)", ("admin",))
    cursore.execute("INSERT OR IGNORE INTO ruoli (nome) VALUES (?)", ("user",))
    cursore.execute("INSERT OR IGNORE INTO ruoli (nome) VALUES (?)", ("tecnico",))
    cursore.execute("INSERT OR IGNORE INTO ruoli (nome) VALUES (?)", ("sysadmin",))
    cursore.execute("INSERT OR IGNORE INTO ruoli (nome) VALUES (?)", ("netadmin",))
    cursore.execute("INSERT OR IGNORE INTO ruoli (nome) VALUES (?)", ("soc_analyst",))


    connessione.commit()
    connessione.close()

if __name__ == "__main__":
    crea_tabelle()
