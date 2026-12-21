# Test automatici del registro delle attività

import database
from audit_log import registra_evento, visualizza_eventi
import menu

def test_registra_evento(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    registra_evento("admin", "admin", "LOGIN", "Accesso riuscito", "Success")
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("admin", "admin", "LOGIN", "Accesso riuscito", "Success")
    assert eventi[0][6].endswith("+00:00")

def test_visualizza_eventi(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    registra_evento("admin", "admin", "LOGIN", "Accesso riuscito", "Success")
    registra_evento("sconosciuto", "sconosciuto", "LOGIN", "Credenziali non valide", "Failed")
    eventi = visualizza_eventi()
    assert len(eventi) == 2
    assert eventi[0][0] > eventi [1][0]
    assert eventi[0][5] == "Failed"
    assert eventi[1][5] == "Success"

def test_registro_vuoto(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    assert visualizza_eventi() == []

def test_login_fallito(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    monkeypatch.setattr("builtins.input", lambda _: "inesistente@labnet.test")
    monkeypatch.setattr(menu, "getpass", lambda _: "prova123")
    menu.login()
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("sconosciuto", "sconosciuto", "LOGIN", "Credenziali non valide", "Failed")

def test_login_riuscito(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    menu.aggiungi_utente("admin", "admin@labnet.test", "prova123", 1)
    monkeypatch.setattr("builtins.input", lambda _: "admin@labnet.test")
    monkeypatch.setattr(menu, "getpass", lambda _: "prova123")
    monkeypatch.setattr(menu, "menu_admin", lambda ruolo, username: None)
    menu.login()
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("admin", "admin", "LOGIN", "Accesso riuscito", "Success")

def test_login_ruolo_non_valido(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    menu.aggiungi_utente("admin", "admin@labnet.test", "prova123", 1)
    monkeypatch.setattr(menu, "cerca_ruolo_id", lambda _: [])
    monkeypatch.setattr("builtins.input", lambda _: "admin@labnet.test")
    monkeypatch.setattr(menu, "getpass", lambda _: "prova123")
    menu.login()
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("admin", "sconosciuto", "LOGIN", "Ruolo non valido", "Failed")

def test_login_ruolo_non_autorizzato(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    menu.aggiungi_ruolo("ospite")
    ruolo_id = menu.cerca_ruolo("ospite")[0][0]
    menu.aggiungi_utente("ospite", "ospite@labnet.test", "prova123", ruolo_id)
    monkeypatch.setattr("builtins.input", lambda _: "ospite@labnet.test")
    monkeypatch.setattr(menu, "getpass", lambda _: "prova123")
    menu.login()
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("ospite", "ospite", "LOGIN", "Ruolo non autorizzato", "Failed")

def test_consultazione_autorizzata(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    menu.menu_audit_log("admin", "Marco")
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("Marco", "admin", "CONSULTAZIONE AUDIT LOG", "Registro attività consultato", "Success")

def test_consultazione_non_autorizzata(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    menu.menu_audit_log("user", "Giorgio")
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("Giorgio", "user", "CONSULTAZIONE AUDIT LOG", "Accesso non autorizzato", "Failed")

def test_creazione_utente_registrata(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    risposte = iter(["1", "Luca", "luca@labnet.test", "2", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(risposte))
    monkeypatch.setattr(menu, "getpass", lambda _: "prova123")
    menu.menu_utenti("admin", "Marco")
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("Marco", "admin", "CREAZIONE UTENTE", "Utente creato: Luca", "Success")

def test_creazione_ruolo_registrata(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    risposte = iter(["1", "auditor", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(risposte))
    menu.menu_ruoli("admin", "Marco")
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("Marco", "admin", "CREAZIONE RUOLO", "Ruolo creato: auditor", "Success")

def test_creazione_server_registrata(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    risposte = iter(["1", "LAB-WEB-01", "192.168.1.50", "Ubuntu Server", "Online", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(risposte))
    menu.menu_server("admin", "Marco")
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("Marco", "admin", "CREAZIONE SERVER", "Server creato: LAB-WEB-01", "Success")

def test_modifica_stato_registrata(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    menu.aggiungi_server("LAB-WEB-01", "192.168.1.50", "Ubuntu Server", "Online")
    risposte = iter(["3", "1", "Offline", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(risposte))
    menu.menu_tecnico("tecnico", "Giuseppe")
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("Giuseppe", "tecnico", "MODIFICA STATO SERVER", "Server ID: 1 - Nuovo stato: Offline", "Success")

def test_modifica_ip_registrata(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    menu.aggiungi_server("LAB-WEB-01", "192.168.1.50", "Ubuntu Server", "Online")
    risposte = iter(["3", "1", "192.168.1.60", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(risposte))
    menu.menu_netadmin("netadmin", "Andrea")
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("Andrea", "netadmin", "MODIFICA IP SERVER", "Server ID: 1 - Nuovo IP: 192.168.1.60", "Success")

def test_operazione_fallita_registrata(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "percorso", tmp_path / "test.db")
    database.crea_tabelle()
    risposte = iter(["1", "LAB-WEB-01", "192.168.1.300", "Ubuntu Server", "Online", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(risposte))
    menu.menu_server("admin", "Marco")
    eventi = visualizza_eventi()
    assert len(eventi) == 1
    assert eventi[0][1:6] == ("Marco", "admin", "GESTIONE SERVER", "Indirizzo IP non valido.", "Failed")
