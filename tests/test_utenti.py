# Test automatici per la gestione degli utenti del gestionale server.

import pytest
import database
from utenti import aggiungi_utente, cerca_utente, modifica_utente, elimina_utente, accedi

@pytest.fixture
def database_test(tmp_path, monkeypatch):
    percorso_test = tmp_path / "archivio_test.db"
    monkeypatch.setattr(database, "percorso", percorso_test)
    database.crea_tabelle()
    

def test_aggiungi_utente(database_test):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    utenti = cerca_utente("mario@test.com")
    assert len(utenti) == 1
    assert utenti[0][1] == "Mario"
    assert utenti[0][2] == "mario@test.com"
    assert utenti[0][3] == 2


def test_utente_inesistente(database_test):
    utenti = cerca_utente("inesistente@test.com")
    assert utenti == []

def test_email_duplicata(database_test):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    with pytest.raises(ValueError):
        aggiungi_utente("Luca", "mario@test.com", "Prova456!", 2)

def test_modifica_utente(database_test):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    modifica_utente(1, "Luca", "luca@test.com", 3)
    utenti = cerca_utente("luca@test.com")
    assert len(utenti) == 1
    assert utenti[0][1] == "Luca"
    assert utenti[0][2] == "luca@test.com"
    assert utenti[0][3] == 3

def test_elimina_utente(database_test):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    elimina_utente(1)
    utenti = cerca_utente("mario@test.com")
    assert utenti == []

def test_login_corretto(database_test):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    utente = accedi("mario@test.com", "Prova123!")
    assert utente is not None
    assert utente[1] == "Mario"

def test_login_errato(database_test):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    utente = accedi("mario@test.com", "PasswordErrata")
    assert utente is None
    
