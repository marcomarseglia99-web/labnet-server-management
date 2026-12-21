# Test automatici delle autorizzazioni e dei permessi degli utenti

from menu import menu_admin, menu_tecnico, menu_user
from menu import menu_sysadmin
from menu import menu_netadmin
from menu import menu_soc_analyst

def test_admin_accesso_negato(capsys):
    menu_admin("user", "Giorgio")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato agli amministratori." in messaggio

def test_admin_accesso_tecnico_negato(capsys):
    menu_admin("tecnico", "Giuseppe")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato agli amministratori." in messaggio

def test_tecnico_accesso_user_negato(capsys):
    menu_tecnico("user", "Giorgio")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato ai tecnici." in messaggio

def test_tecnico_accesso_admin_negato(capsys):
    menu_tecnico("admin", "Marco")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato ai tecnici." in messaggio

def test_user_accesso_tecnico_negato(capsys):
    menu_user("tecnico")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato agli utenti." in messaggio

def test_user_accesso_admin_negato(capsys):
    menu_user("admin")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato agli utenti." in messaggio

def test_sysadmin_accesso_user_negato(capsys):
    menu_sysadmin("user", "Giorgio")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato ai System Administrator." in messaggio

def test_netadmin_accesso_user_negato(capsys):
    menu_netadmin("user", "Giorgio")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato ai Network Administrator." in messaggio

def test_soc_analyst_accesso_user_negato(capsys):
    menu_soc_analyst("user", "Giorgio")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato ai SOC Analyst." in messaggio
