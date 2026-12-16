# Gestione dei ruoli

from database import connetti

# Inserimento di un nuovo ruolo
def aggiungi_ruolo(nome: str) -> None:
    """Aggiungi un ruolo al database."""

    # Controllo del nome
    nome = nome.strip().lower()
    if not nome:
        raise ValueError("Il nome del ruolo non può essere vuoto.")

    connessione = connetti()
    cursore = connessione.cursor()

    # Controllo ruolo duplicato
    cursore.execute("SELECT id FROM ruoli WHERE nome = ?", (nome,))
    if cursore.fetchall():
        connessione.close()
        raise ValueError("Ruolo già esistente.")

    # Inserimento del nuovo ruolo
    cursore.execute("INSERT INTO ruoli (nome) VALUES (?)", (nome,))

    connessione.commit()
    connessione.close()

# Visualizzare i ruoli
def mostra_ruoli() -> list:
    """Restituisce tutti i ruoli."""
    connessione = connetti()
    cursore = connessione.cursor()
    cursore.execute("SELECT * FROM ruoli")
    ruoli = cursore.fetchall()
    connessione.close()
    return ruoli

# Modifica di un ruolo
def modifica_ruolo(id: int, nome: str) -> None:
    """Modifica il nome di un ruolo."""

    # Controllo del nome
    nome = nome.strip().lower()
    if not nome:
        raise ValueError("Il nome del ruolo non può essere vuoto.")

    connessione = connetti()
    cursore = connessione.cursor()

    # Controllo esistenza ruolo
    cursore.execute("SELECT nome FROM ruoli WHERE id = ?", (id,))
    ruolo = cursore.fetchall()

    if not ruolo:
        connessione.close()
        raise ValueError("Ruolo non trovato.")

    # Protezione dei ruoli principali
    if ruolo[0][0] in ("admin", "user", "tecnico", "sysadmin", "netadmin", "soc_analyst"):
        connessione.close()
        raise ValueError("Non puoi modificare un ruolo principale.")

    # Controllo ruolo duplicato
    cursore.execute(
        "SELECT id FROM ruoli WHERE nome = ? AND id != ?",
        (nome, id)
    )

    if cursore.fetchall():
        connessione.close()
        raise ValueError("Ruolo già esistente.")

    # Aggiornamento del ruolo
    cursore.execute("UPDATE ruoli SET nome = ? WHERE id = ?", (nome, id))

    connessione.commit()
    connessione.close()

# Eliminazione di un ruolo
def elimina_ruolo(id: int) -> None:
    """Elimina un ruolo dal database."""

    connessione = connetti()
    cursore = connessione.cursor()

    # Controllo esistenza ruolo
    cursore.execute("SELECT nome FROM ruoli WHERE id = ?", (id,))
    ruolo = cursore.fetchall()

    if not ruolo:
        connessione.close()
        raise ValueError("Ruolo non trovato.")

    # Protezione dei ruoli principali
    if ruolo[0][0] in ("admin", "user", "tecnico", "sysadmin", "netadmin", "soc_analyst"):
        connessione.close()
        raise ValueError("Non puoi eliminare un ruolo principale.")

    # Controllo utenti associati
    cursore.execute("SELECT id FROM utenti WHERE ruolo_id = ?", (id,))

    if cursore.fetchall():
        connessione.close()
        raise ValueError("Il ruolo è associato a uno o più utenti.")

    # Eliminazione del ruolo
    cursore.execute("DELETE FROM ruoli WHERE id = ?", (id,))

    connessione.commit()
    connessione.close()

# Ricerca di un ruolo
def cerca_ruolo(nome: str) -> list:
    """Cerca il ruolo tramite il nome."""

    # Controllo del nome
    nome = nome.strip().lower()
    if not nome:
        raise ValueError("Il nome del ruolo non può essere vuoto.")

    connessione = connetti()
    cursore = connessione.cursor()

    # Ricerca del ruolo
    cursore.execute("SELECT * FROM ruoli WHERE nome = ?", (nome,))

    ruoli = cursore.fetchall()
    connessione.close()
    return ruoli

# Ricerca di un ruolo tramite ID
def cerca_ruolo_id(id: int) -> list:
    """Cerca un ruolo tramite il suo ID."""
    connessione = connetti()
    cursore = connessione.cursor()
    cursore.execute("SELECT * FROM ruoli WHERE id = ?", (id,))
    ruoli = cursore.fetchall()
    connessione.close()
    return ruoli
