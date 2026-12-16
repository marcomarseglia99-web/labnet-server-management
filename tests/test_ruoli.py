# Test automatici per la gestione dei ruoli del gestionale server

import pytest
import database
from ruoli import aggiungi_ruolo, cerca_ruolo, mostra_ruoli, modifica_ruolo, elimina_ruolo

@pytest.fixture
def database_test(tmp_path, monkeypatch):
    percorso_test = tmp_path / "archivio_test.db"
    monkeypatch.setattr(database, "percorso", percorso_test)
    database.crea_tabelle()

def test_aggiungi_ruolo(database_test):
    aggiungi_ruolo("operatore")
    ruoli = cerca_ruolo("operatore")
    assert len(ruoli) == 1
    assert ruoli[0][1] == "operatore"

def test_ruolo_inesistente(database_test):
    ruoli = cerca_ruolo("inesistente")
    assert ruoli == []

def test_mostra_ruoli(database_test):
    ruoli = mostra_ruoli()
    assert len(ruoli) == 6
    assert (1, "admin") in ruoli
    assert (2, "user") in ruoli
    assert (3, "tecnico") in ruoli
    assert (4, "sysadmin") in ruoli
    assert (5, "netadmin") in ruoli
    assert (6, "soc_analyst") in ruoli

def test_ruolo_duplicato(database_test):
    with pytest.raises(ValueError):
        aggiungi_ruolo("admin")

def test_modifica_ruolo(database_test):
    aggiungi_ruolo("operatore")
    modifica_ruolo(7, "responsabile")
    ruoli = cerca_ruolo("responsabile")
    assert len(ruoli) == 1
    assert ruoli[0][1] == "responsabile"

def test_elimina_ruolo(database_test):
    aggiungi_ruolo("operatore")
    elimina_ruolo(7)
    ruoli = cerca_ruolo("operatore")
    assert ruoli == []

def test_protezione_modifica_ruolo(database_test):
    with pytest.raises(ValueError):
        modifica_ruolo(1, "responsabile")
    with pytest.raises(ValueError):
        modifica_ruolo(2, "responsabile")
    with pytest.raises(ValueError):
        modifica_ruolo(3, "responsabile")
    with pytest.raises(ValueError):
        modifica_ruolo(4, "responsabile")
    with pytest.raises(ValueError):
        modifica_ruolo(5, "responsabile")
    with pytest.raises(ValueError):
        modifica_ruolo(6, "responsabile")

def test_protezione_elimina_ruolo(database_test):
    with pytest.raises(ValueError):
        elimina_ruolo(1)
    with pytest.raises(ValueError):
        elimina_ruolo(2)
    with pytest.raises(ValueError):
        elimina_ruolo(3)
    with pytest.raises(ValueError):
        elimina_ruolo(4)
    with pytest.raises(ValueError):
        elimina_ruolo(5)
    with pytest.raises(ValueError):
        elimina_ruolo(6)
        