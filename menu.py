# Gestione del menu interattivo e dei permessi

import sqlite3
from getpass import getpass
from utenti import accedi, aggiungi_utente, cerca_utente, elimina_utente, modifica_utente, mostra_utenti
from ruoli import cerca_ruolo_id, aggiungi_ruolo, mostra_ruoli, modifica_ruolo, elimina_ruolo, cerca_ruolo
from server import aggiungi_server, mostra_server, modifica_server, elimina_server, cerca_server, modifica_stato_server
from server import modifica_ip_server

def login() -> None:
    """Gestisce l'accesso degli utenti al gestionale."""
    email = input("Inserisci la tua email: ")
    password = getpass("Inserisci la tua password: ")
    utente = accedi(email, password)
    if utente is None:
        print("Email o password non valide.")
        return

    ruoli = cerca_ruolo_id(utente[4])
    if not ruoli:
        print("Ruolo non valido. Accesso negato.")
        return

    ruolo = ruoli[0][1]
    if ruolo == "admin":
        menu_admin(ruolo)
    elif ruolo == "tecnico":
        menu_tecnico(ruolo)
    elif ruolo == "user":
        menu_user(ruolo)
    elif ruolo == "sysadmin":
        menu_sysadmin(ruolo)
    elif ruolo == "netadmin":
        menu_netadmin(ruolo)
    elif ruolo == "soc_analyst":
        menu_soc_analyst(ruolo)
    else:
        print("Ruolo non autorizzato. Accesso negato.")

def menu_admin(ruolo: str) -> None:
    """Gestisce il menu riservato agli amministratori."""
    if ruolo != "admin":
        print("Accesso riservato agli amministratori.")
        return
    while True:
        print("\n--- MENU AMMINISTRATORE ---")
        print("1. Gestione utenti")
        print("2. Gestione ruoli")
        print("3. Gestione server")
        print("0. Esci")
        scelta = input("Seleziona un'opzione: ")
        if scelta == "1":
            menu_utenti(ruolo)
        elif scelta == "2":
            menu_ruoli(ruolo)
        elif scelta == "3":
            menu_server(ruolo)
        elif scelta == "0":
            break
        else:
            print("Scelta non valida. Riprova.")

def menu_utenti(ruolo: str) -> None:
    """Gestisce le operazioni amministrative sugli utenti."""
    if ruolo != "admin":
        print("Accesso riservato agli amministratori.")
        return
    while True:
        print("\n--- GESTIONE UTENTI ---")
        print("1. Aggiungi utente")
        print("2. Visualizza utenti")
        print("3. Modifica utente")
        print("4. Elimina utente")
        print("5. Cerca utente")
        print("0. Torna indietro")

        scelta = input("Seleziona un'opzione: ")
        try:
            if scelta == "1":
                username = input("Inserisci l'username: ")
                email = input("Inserisci l'email: ")
                password = getpass("Inserisci la password: ")
                ruolo_id = int(input("Inserisci l'ID del ruolo: "))
                aggiungi_utente(username, email, password, ruolo_id)
                print("Utente aggiunto con successo.")
            elif scelta == "2":
                utenti = mostra_utenti()
                for utente in utenti:
                    print(f"ID: {utente[0]} | Username: {utente[1]} | Email: {utente[2]} | Ruolo ID: {utente[3]}")
            elif scelta == "3":
                id = int(input("Inserisci l'ID dell'utente da modificare: "))
                username = input("Inserisci il nuovo username: ")
                email = input("Inserisci il nuovo indirizzo email: ")
                ruolo_id = int(input("Inserisci il nuovo ID del ruolo: "))
                modifica_utente(id, username, email, ruolo_id)
                print("Utente modificato con successo.")
            elif scelta == "4":
                id = int(input("Inserisci l'ID dell'utente da eliminare: "))
                elimina_utente(id)
                print("Utente eliminato con successo.")
            elif scelta == "5":
                email = input("Inserisci l'indirizzo email da cercare: ")
                utenti = cerca_utente(email)
                if not utenti:
                    print("Utente non trovato.")
                else:
                    utente = utenti[0]
                    print(f"ID: {utente[0]} | Username: {utente[1]} | Email: {utente[2]} | Ruolo ID: {utente[3]}")
            elif scelta == "0":
                break
            else:
                print("Scelta non valida. Riprova.")
        except ValueError as errore:
            print(f"Errore: {errore}")
        except sqlite3.Error:
            print("Errore durante l'operazione sul database.")

def menu_ruoli(ruolo: str) -> None:
    """Gestisce le operazioni amministrative dei ruoli."""
    if ruolo != "admin":
        print("Accesso riservato agli amministratori.")
        return
    while True:
        print("\n--- GESTIONE RUOLI ---")
        print("1. Aggiungi ruolo")
        print("2. Visualizza ruoli")
        print("3. Modifica ruolo.")
        print("4. Elimina ruolo")
        print("5. Cerca ruolo")
        print("0. Torna indietro")

        scelta = input("Seleziona un'opzione: ")
        try:
            if scelta == "1":
                nome = input("Inserisci il nome del ruolo: ")
                aggiungi_ruolo(nome)
                print("Ruolo aggiunto con successo.")
            elif scelta == "2":
                ruoli = mostra_ruoli()
                for elemento in ruoli:
                    print(f"ID: {elemento[0]} | Nome: {elemento[1]}")
            elif scelta == "3":
                id = int(input("Inserisci l'ID del ruolo da modificare: "))
                nome = input("Inserisci il nuovo nome del ruolo: ")
                modifica_ruolo(id, nome)
                print("Ruolo modificato con successo.")
            elif scelta == "4":
                id = int(input("Inserisci l'ID del ruolo da eliminare: "))
                elimina_ruolo(id)
                print("Ruolo eliminato con successo.")
            elif scelta == "5":
                nome = input("Inserisci il nome del ruolo da cercare: ")
                ruoli = cerca_ruolo(nome)
                if not ruoli:
                    print("Ruolo non trovato.")
                else:
                    elemento = ruoli[0]
                    print(f"ID: {elemento[0]} | Nome: {elemento[1]}")
            elif scelta == "0":
                break
            else:
                print("Scelta non valida. Riprova.")
        except ValueError as errore:
            print(f"Errore: {errore}")
        except sqlite3.Error:
            print("Errore durante l'operazione sul database.")

def menu_server(ruolo: str) -> None:
    """Gestisce le operazioni amministrative sui server."""
    if ruolo != "admin":
        print("Accesso riservato agli amministratori.")
        return
    while True:
        print("\n--- GESTIONE SERVER ---")
        print("1. Aggiungi server")
        print("2. Visualizza server")
        print("3. Modifica server")
        print("4. Elimina server")
        print("5. Cerca server")
        print("0. Torna indietro")

        scelta = input("Seleziona un'opzione: ")
        try:
            if scelta == "1":
                nome = input("Inserisci il nome del server: ")
                ip = input("Inserisci l'indirizzo IP del server: ")
                sistema = input("Inserisci il sistema operativo del server: ")
                stato = input("Inserisci lo stato del server: ")
                aggiungi_server(nome, ip, sistema, stato)
                print("Server aggiunto con successo.")
            elif scelta == "2":
                server = mostra_server()
                for elemento in server:
                    print(f"ID: {elemento[0]} | Nome: {elemento[1]} | IP: {elemento[2]} | Sistema: {elemento[3]} | Stato: {elemento[4]}")
            elif scelta == "3":
                id = int(input("Inserisci l'ID del server da modificare: "))
                nome = input("Inserisci il nome del server: ")
                ip = input("Inserisci il nuovo indirizzo IP del server: ")
                sistema = input("Inserisci il nuovo sistema operativo del server: ")
                stato = input("Inserisci il nuovo stato del server: ")
                modifica_server(id, nome, ip, sistema, stato)
                print("Server modificato con successo.")
            elif scelta == "4":
                id = int(input("Inserisci l'ID del server da eliminare: "))
                elimina_server(id)
                print("Server eliminato con successo.")
            elif scelta == "5":
                nome = input("Inserisci il nome del server da cercare: ")
                server = cerca_server(nome)
                if not server:
                    print("Server non trovato.")
                else:
                    for elemento in server:
                        print(f"ID: {elemento[0]} | Nome: {elemento[1]} | IP: {elemento[2]} | Sistema: {elemento[3]} | Stato: {elemento[4]}")
            elif scelta == "0":
                break
            else:
                print("Scelta non valida. Riprova.")
        except ValueError as errore:
            print(f"Errore: {errore}")
        except sqlite3.Error:
            print("Errore durante l'operazione sul database.")

def menu_tecnico(ruolo: str) -> None:
    """Gestisce le operazioni consentite al tecnico."""
    if ruolo != "tecnico":
        print("Accesso riservato ai tecnici.")
        return
    while True:
        print("\n--- MENU TECNICO ---")
        print("1. Visualizza server")
        print("2. Cerca server")
        print("3. Modifica stato del server")
        print("0. Esci")

        scelta = input("Seleziona un'opzione: ")
        try:
            if scelta == "1":
                server = mostra_server()
                for elemento in server:
                    print(f"ID: {elemento[0]} | Nome: {elemento[1]} | IP: {elemento[2]} | Sistema: {elemento[3]} | Stato: {elemento[4]}")
            elif scelta == "2":
                nome = input("Inserisci il nome del server da cercare: ")
                server = cerca_server(nome)
                if not server:
                    print("Server non trovato.")
                else:
                    for elemento in server:
                        print(f"ID: {elemento[0]} | Nome: {elemento[1]} | IP: {elemento[2]} | Sistema: {elemento[3]} | Stato: {elemento[4]}")
            elif scelta == "3":
                id = int(input("Inserisci l'ID del server: "))
                stato = input("Inserisci il nuovo stato del server: ")
                modifica_stato_server(id, stato)
                print("Stato del server modificato con successo.")
            elif scelta == "0":
                break
            else:
                print("Scelta non valida. Riprova.")
        except ValueError as errore:
            print(f"Errore: {errore}")
        except sqlite3.Error:
            print("Errore durante l'operazione sul database.")

def menu_user(ruolo: str) -> None:
    """Gestisce le operazioni consentite all'utente."""
    if ruolo != "user":
        print("Accesso riservato agli utenti.")
        return
    while True:
        print("\n--- MENU UTENTE ---")
        print("1. Visualizza server")
        print("2. Cerca server")
        print("0. Esci")

        scelta = input("Seleziona un'opzione: ")
        try:
            if scelta == "1":
                server = mostra_server()
                for elemento in server:
                    print(f"ID: {elemento[0]} | Nome: {elemento[1]} | IP: {elemento[2]} | Sistema: {elemento[3]} | Stato: {elemento[4]}")
            elif scelta == "2":
                nome = input("Inserisci il nome del server da cercare: ")
                server = cerca_server(nome)
                if not server:
                    print("Server non trovato.")
                else:
                    for elemento in server:
                        print(f"ID: {elemento[0]} | Nome: {elemento[1]} | IP: {elemento[2]} | Sistema: {elemento[3]} | Stato: {elemento[4]}")
            elif scelta == "0":
                break
            else:
                print("Scelta non valida. Riprova.")
        except ValueError as errore:
            print(f"Errore: {errore}")
        except sqlite3.Error:
            print("Errore durante l'operazione sul database.")

def menu_sysadmin(ruolo: str) -> None:
    """Gestisce il menu riservato ai System Administrator."""
    if ruolo != "sysadmin":
        print("Accesso riservato ai System Administrator.")
        return
    while True:
        print("\n--- MENU SYSTEM ADMINISTRATOR ---")
        print("1. Aggiungi server")
        print("2. Visualizza server")
        print("3. Modifica server")
        print("4. Elimina server")
        print("5. Cerca server")
        print("6. Aggiorna stato operativo")
        print("0. Esci")

        scelta = input("Seleziona un'opzione: ")
        try:
            if scelta == "1":
                nome = input("Inserisci il nome del server: ")
                ip = input("Inserisci l'indirizzo IP del server: ")
                sistema = input("Inserisci il sistema operativo del server: ")
                stato = input("Inserisci lo stato operativo del server: ")
                aggiungi_server(nome, ip, sistema, stato)
                print("Server aggiunto con successo.")
            elif scelta == "2":
                server = mostra_server()
                for s in server:
                    print(f"ID: {s[0]} | Nome: {s[1]} | IP: {s[2]} | Sistema: {s[3]} | Stato: {s[4]}")
            elif scelta == "3":
                id = int(input("Inserisci l'ID del server da modificare: "))
                nome = input("Inserisci il nuovo nome del server: ")
                ip = input("Inserisci il nuovo indirizzo IP del server: ")
                sistema = input("Inserisci il nuovo sistema operativo del server: ")
                stato = input("Inserisci il nuovo stato operativo del server: ")
                modifica_server(id, nome, ip, sistema, stato)
                print("Server modificato con successo.")
            elif scelta == "4":
                id = int(input("Inserisci l'ID del server da eliminare: "))
                elimina_server(id)
                print("Server eliminato con successo.")
            elif scelta == "5":
                nome = input("Inserisci il nome del server da cercare: ")
                server = cerca_server(nome)
                if not server:
                    print("Server non trovato.")
                else:
                    for s in server:
                        print(f"ID: {s[0]} | Nome: {s[1]} | IP: {s[2]} | Sistema: {s[3]} | Stato: {s[4]}")
            elif scelta == "6":
                id = int(input("Inserisci l'ID del server: "))
                stato = input("Inserisci il nuovo stato operativo: ")
                modifica_stato_server(id, stato)
                print("Stato del server aggiornato con successo.")
            elif scelta == "0":
                break
            else:
                print("Scelta non valida. Riprova.")
        except ValueError as errore:
            print(f"Errore: {errore}")
        except sqlite3.Error as errore:
            print(f"Errore del database: {errore}")

def menu_netadmin(ruolo: str) -> None:
    """Gestisce il menu riservato ai Network Administrator"""
    if ruolo != "netadmin":
        print("Accesso riservato ai Network Administrator.")
        return
    while True:
        print("\n--- MENU NETWORK ADMINISTRATOR ---")
        print("1. Visualizza server")
        print("2. Cerca server")
        print("3. Modifica indirizzo IP")
        print("0. Esci")

        scelta = input("Seleziona un'opzione: ")
        try:
            if scelta == "1":
                server = mostra_server()
                for s in server:
                    print(f"ID: {s[0]} | Nome: {s[1]} | IP: {s[2]} | Sistema: {s[3]} | Stato: {s[4]}")
            elif scelta == "2":
                nome = input("Inserisci il nome del server da cercare: ")
                server = cerca_server(nome)
                if not server:
                    print("Server non trovato.")
                else:
                    for s in server:
                        print(f"ID: {s[0]} | Nome: {s[1]} | IP: {s[2]} | Sistema: {s[3]} | Stato: {s[4]}")
            elif scelta == "3":
                id = int(input("Inserisci l'ID del server: "))
                ip = input("Inserisci il nuovo indirizzo IP del server: ")
                modifica_ip_server(id,ip)
                print("Indirizzo IP modificato con successo.")
            elif scelta == "0":
                break
            else:
                print("Scelta non valida. Riprova.")
        except ValueError as errore:
            print(f"Errore: {errore}")
        except sqlite3.Error as errore:
            print(f"Errore del database: {errore}")

def menu_soc_analyst(ruolo: str) -> None:
    if ruolo != "soc_analyst":
        print("Accesso riservato ai SOC Analyst.")
        return

    while True:
        print("\n--- MENU SOC ANALYST ---")
        print("1. Visualizza server")
        print("2. Cerca server")
        print("0. Esci")

        scelta = input("Seleziona un'opzione: ")

        try:
            if scelta == "1":
                server = mostra_server()
                for s in server:
                    print(f"ID: {s[0]} | Nome: {s[1]} | IP: {s[2]} | Sistema: {s[3]} | Stato: {s[4]}")
            elif scelta == "2":
                nome = input("Inserisci il nome del server da cercare: ")
                server = cerca_server(nome)
                if not server:
                    print("Server non trovato.")
                else:
                    for s in server:
                        print(f"ID: {s[0]} | Nome: {s[1]} | IP: {s[2]} | Sistema: {s[3]} | Stato: {s[4]}")
            elif scelta == "0":
                break

            else:
                print("Scelta non valida. Riprova.")

        except sqlite3.Error as errore:
            print(f"Errore del database: {errore}")
