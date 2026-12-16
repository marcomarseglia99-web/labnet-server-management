# Test automatici per la gestione dei server informatici

import pytest
import database
from server import aggiungi_server, cerca_server, mostra_server, modifica_server, modifica_stato_server, elimina_server
from server import modifica_ip_server
import server

@pytest.fixture
def database_test(tmp_path, monkeypatch):
    percorso_test = tmp_path / "archivio_test.db"
    monkeypatch.setattr(database, "percorso", percorso_test)
    database.crea_tabelle()

def test_aggiungi_server(database_test):
    aggiungi_server("Labnet-Test", "192.168.1.50", "Ubuntu Server", "Attivo")
    server = cerca_server("Labnet-Test")
    assert len(server) == 1
    assert server[0][1] == "Labnet-Test"
    assert server[0][2] == "192.168.1.50"
    assert server[0][3] == "Ubuntu Server"
    assert server[0][4] == "Attivo"

def test_server_inesistente(database_test):
    server = cerca_server("inesistente")
    assert server == []

def test_mostra_server(database_test):
    aggiungi_server("Labnet-Web", "192.168.1.10", "Ubuntu Server", "Attivo")
    aggiungi_server("Labnet-DB", "192.168.1.20", "Debian", "Attivo")
    server = mostra_server()
    assert len(server) == 2
    assert (1, "Labnet-Web", "192.168.1.10", "Ubuntu Server", "Attivo") in server
    assert (2, "Labnet-DB", "192.168.1.20", "Debian", "Attivo") in server

def test_ip_duplicato(database_test):
    aggiungi_server("Labnet-Web", "192.168.1.10", "Ubuntu Server", "Attivo")
    with pytest.raises(ValueError):
        aggiungi_server("Labnet-DB", "192.168.1.10", "Debian", "Attivo")

def test_modifica_server(database_test):
    aggiungi_server("Labnet-Web", "192.168.1.10", "Ubuntu Server", "Attivo")
    modifica_server(1, "Labnet-Web2", "192.168.1.15", "Debian", "Inattivo")
    server = cerca_server("Labnet-Web2")
    assert len(server) == 1
    assert server[0][0] == 1
    assert server[0][1] == "Labnet-Web2"
    assert server[0][2] == "192.168.1.15"
    assert server[0][3] == "Debian"
    assert server[0][4] == "Inattivo"

def test_modifica_stato_server(database_test):
    aggiungi_server("Labnet-Web", "192.168.1.10", "Ubuntu Server", "Attivo")
    modifica_stato_server(1, "Manutenzione")
    server = cerca_server("Labnet-Web")
    assert len(server) == 1
    assert server[0][0] == 1
    assert server[0][1] == "Labnet-Web"
    assert server[0][2] == "192.168.1.10"
    assert server[0][3] == "Ubuntu Server"
    assert server[0][4] == "Manutenzione"

def test_elimina_server(database_test):
    aggiungi_server("Labnet-Web", "192.168.1.10", "Ubuntu Server", "Attivo")
    elimina_server(1)
    server = cerca_server("Labnet-Web")
    assert server == []

def test_modifica_ip_server(database_test):
    aggiungi_server("LABNET-TEST-01", "192.168.1.50", "Ubuntu Server", "Online")
    modifica_ip_server(1, "192.168.1.60")
    server = cerca_server("LABNET-TEST-01")
    assert len(server) == 1
    assert server[0][0] == 1
    assert server[0][1] == "LABNET-TEST-01"
    assert server[0][2] == "192.168.1.60"
    assert server[0][3] == "Ubuntu Server"
    assert server[0][4] == "Online"

def test_modifica_ipv6_server(database_test):
    aggiungi_server("LABNET-TEST-01", "192.168.1.50", "Ubuntu Server", "Online")
    modifica_ip_server(1, "fd00:0:0::10")
    server = cerca_server("LABNET-TEST-01")
    assert len(server) == 1
    assert server[0][0] == 1
    assert server[0][1] == "LABNET-TEST-01"
    assert server[0][2] == "fd00::10"
    assert server[0][3] == "Ubuntu Server"
    assert server[0][4] == "Online"

def test_modifica_ip_duplicato(database_test):
    aggiungi_server("LABNET-TEST-01", "192.168.1.10", "Ubuntu Server", "Online")
    aggiungi_server("LABNET-DB-01", "192.168.1.20", "Debian", "Online")
    with pytest.raises(ValueError):
        modifica_ip_server(2, "192.168.1.10")
        server = cerca_server("LABNET-DB-01")
        assert server[0][2] == "192.168.1.20"

def test_modifica_ip_non_valido(database_test):
    aggiungi_server("LABNET-TEST-01", "192.168.1.50", "Ubuntu Server", "Online")
    with pytest.raises(ValueError):
        modifica_ip_server(1, "999.168.1.50")
        server = cerca_server("LABNET-TEST-01")
        assert server[0][2] == "192.168.1.50"

def test_modifica_ip_vuoto(database_test):
    aggiungi_server("LABNET-TEST-01", "192.168.1.50", "Ubuntu Server", "Online")
    with pytest.raises(ValueError):
        modifica_ip_server(1, "")
        server = cerca_server("LABNET-TEST-01")
        assert server[0][2] == "192.168.1.50"

def test_modifica_ip_server_inesistente(database_test):
    with pytest.raises(ValueError):
        modifica_ip_server(99, "192.168.1.60")
