# Test automatici delle autorizzazioni e dei permessi degli utenti

from menu import menu_admin, menu_tecnico, menu_user

def test_admin_accesso_negato(capsys):
    menu_admin("user")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato agli amministratori." in messaggio

def test_admin_accesso_tecnico_negato(capsys):
    menu_admin("tecnico")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato agli amministratori." in messaggio

def test_tecnico_accesso_user_negato(capsys):
    menu_tecnico("user")
    messaggio = capsys.readouterr().out
    assert "Accesso riservato ai tecnici." in messaggio

def test_tecnico_accesso_admin_negato(capsys):
    menu_tecnico("admin")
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
