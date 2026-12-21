# Test automatici dell'applicazione web Flask

import pytest
from app import app
import database
from utenti import aggiungi_utente, cerca_utente
from server import aggiungi_server, cerca_server
@pytest.fixture
def client(monkeypatch, tmp_path):
    monkeypatch.setitem(app.config, "TESTING", True)

    percorso_test = tmp_path / "archivio_test.db"
    monkeypatch.setattr(database, "percorso", percorso_test)
    database.crea_tabelle()
    return app.test_client()


def test_pagina_login(client):
    risposta = client.get("/login")
    assert risposta.status_code == 200
    assert "Accesso al gestionale" in risposta.get_data(as_text=True)


def test_accesso_senza_login(client):
    risposta = client.get("/")
    assert risposta.status_code == 302
    assert risposta.headers["Location"] == "/login"


def test_login_valido(client):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    client.get("/login")
    with client.session_transaction() as sessione:
        csrf_token = sessione["csrf_token"]
    risposta = client.post("/login", data={"email": "mario@test.com", "password": "Prova123!", "csrf_token": csrf_token})
    assert risposta.status_code == 302
    assert risposta.headers["Location"] == "/"
    with client.session_transaction() as sessione:
        assert sessione["username"] == "Mario"
        assert sessione["ruolo"] == "user"


def test_login_non_valido(client):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    client.get("/login")
    with client.session_transaction() as sessione:
        csrf_token = sessione["csrf_token"]
    risposta = client.post("/login", data={"email": "mario@test.com", "password": "Errata123!", "csrf_token": csrf_token})
    assert risposta.status_code == 302
    assert risposta.headers["Location"] == "/login"
    with client.session_transaction() as sessione:
        assert "utente_id" not in sessione

def test_accesso_utenti_negato(client):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    with client.session_transaction() as sessione:
        sessione["utente_id"] = cerca_utente("mario@test.com")[0][0]
        sessione["username"] = "Mario"
        sessione["email"] = "mario@test.com"
        sessione["ruolo"] = "user"
    risposta = client.get("/utenti")
    assert risposta.status_code == 403


def test_accesso_utenti_admin(client):
    aggiungi_utente("AdminTest", "admin@test.com", "Prova123!", 1)
    with client.session_transaction() as sessione:
        sessione.update({"utente_id": cerca_utente("admin@test.com")[0][0], "username": "AdminTest", "email": "admin@test.com", "ruolo": "admin"})
    risposta = client.get("/utenti")
    assert risposta.status_code == 200


@pytest.mark.parametrize("ruolo, ruolo_id, codice_atteso", [("admin", 1, 200), ("user", 2, 403), ("tecnico", 3, 403), ("sysadmin", 4, 200), ("netadmin", 5, 200), ("soc_analyst", 6, 200)])
def test_accesso_audit_log(client, ruolo, ruolo_id, codice_atteso):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", ruolo_id)
    with client.session_transaction() as sessione:
        sessione.update({"utente_id": cerca_utente("mario@test.com")[0][0], "username": "Mario", "email": "mario@test.com", "ruolo": ruolo})
    risposta = client.get("/audit-log")
    assert risposta.status_code == codice_atteso


def test_csrf_mancante(client):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", 2)
    client.get("/login")
    risposta = client.post("/login", data={"email": "mario@test.com", "password": "Prova123!"})
    assert risposta.status_code == 400


@pytest.mark.parametrize("ruolo, ruolo_id, codice_atteso", [("admin", 1, 302), ("user", 2, 403), ("tecnico", 3, 403), ("sysadmin", 4, 302), ("netadmin", 5, 302), ("soc_analyst", 6, 403)])
def test_modifica_ip_server(client, ruolo, ruolo_id, codice_atteso):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", ruolo_id)
    aggiungi_server("LABNET-TEST-01", "192.168.105.250", "Ubuntu Server", "Online")
    server_id = cerca_server("LABNET-TEST-01")[0][0]
    client.get("/login")
    with client.session_transaction() as sessione:
        sessione.update({"utente_id": cerca_utente("mario@test.com")[0][0], "username": "Mario", "email": "mario@test.com", "ruolo": ruolo})
        csrf_token = sessione["csrf_token"]
    risposta = client.post(f"/server/{server_id}/ip", data={"ip": "192.168.105.251", "csrf_token": csrf_token})
    assert risposta.status_code == codice_atteso
    ip_attuale = cerca_server("LABNET-TEST-01")[0][2]
    ip_atteso = "192.168.105.251" if codice_atteso == 302 else "192.168.105.250"
    assert ip_attuale == ip_atteso


@pytest.mark.parametrize("ruolo, ruolo_id, codice_atteso", [("admin", 1, 302), ("user", 2, 403), ("tecnico", 3, 302), ("sysadmin", 4, 302), ("netadmin", 5, 403), ("soc_analyst", 6, 403)])
def test_modifica_stato_server(client, ruolo, ruolo_id, codice_atteso):
    aggiungi_utente("Mario", "mario@test.com", "Prova123!", ruolo_id)
    aggiungi_server("LABNET-TEST-01", "192.168.105.250", "Ubuntu Server", "Online")
    server_id = cerca_server("LABNET-TEST-01")[0][0]
    client.get("/login")
    with client.session_transaction() as sessione:
        sessione.update({"utente_id": cerca_utente("mario@test.com")[0][0], "username": "Mario", "email": "mario@test.com", "ruolo": ruolo})
        csrf_token = sessione["csrf_token"]
    risposta = client.post(f"/server/{server_id}/stato", data={"stato": "Maintenance", "csrf_token": csrf_token})
    assert risposta.status_code == codice_atteso
    stato_attuale = cerca_server("LABNET-TEST-01")[0][4]
    stato_atteso = "Maintenance" if codice_atteso == 302 else "Online"
    assert stato_attuale == stato_atteso
