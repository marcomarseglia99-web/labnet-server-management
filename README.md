# Labnet - Gestionale Server Informatici

**Python 3.14 | SQLite | CLI | RBAC | IPAM | Pytest | Application Security**

**Stato del progetto:** versione CLI di laboratorio implementata e collaudata — 6 ruoli predefiniti, 4 server simulati nell'inventario locale, 37 test automatici superati (16 dicembre 2026).

Labnet è un applicativo gestionale sviluppato in Python con architettura modulare, interfaccia a riga di comando (CLI) e database relazionale SQLite, progettato per la gestione centralizzata di utenti, ruoli, autorizzazioni e inventario dei server informatici.

Il progetto nasce con l'obiettivo di integrare competenze di programmazione Python, amministrazione dei sistemi informatici, networking e cybersecurity, applicando principi di autenticazione, controllo degli accessi basato sui ruoli (RBAC), integrità dei dati e testing automatizzato.

## Obiettivi del progetto

- Sviluppare un gestionale modulare per l'amministrazione di utenti e risorse informatiche.
- Implementare autenticazione, differenziazione dei privilegi e protezione delle credenziali.
- Gestire l'inventario dei server attraverso dati strutturati e persistenti.
- Applicare tecniche di validazione degli input, sicurezza applicativa e testing automatizzato.
- Predisporre una base applicativa per la futura integrazione con infrastrutture Linux e strumenti di monitoraggio della rete.

## Architettura software

L'applicativo adotta un'architettura modulare basata sul principio della Separation of Concerns (SoC), separando l'interfaccia CLI, la logica applicativa, i controlli di autorizzazione e il livello di accesso al database SQLite.

- **main.py**: Entry point dell'applicativo, responsabile dell'inizializzazione del database e dell'avvio del sistema di autenticazione.
- **menu.py**: Gestione dell'interfaccia CLI, del processo di autenticazione, del controllo degli accessi basato sui ruoli (RBAC), dei sei menu dedicati e delle operazioni consentite agli utenti.
- **utenti.py**: Gestione delle operazioni CRUD sugli utenti, validazione dei dati, verifica delle credenziali e protezione delle password mediante hashing con Werkzeug.
- **ruoli.py**: Gestione delle operazioni CRUD sui ruoli, protezione dei ruoli predefiniti e controllo dell'integrità delle associazioni tra utenti e ruoli.
- **server.py**: Gestione dell'inventario dei server informatici mediante operazioni CRUD, validazione degli indirizzi IPv4 e IPv6, prevenzione degli indirizzi IP duplicati, modifica dedicata del solo indirizzo IP mediante `modifica_ip_server()` e aggiornamento manuale dello stato operativo dei server.
- **database.py**: Gestione del livello di persistenza dei dati mediante SQLite, inizializzazione dello schema relazionale, gestione delle connessioni e applicazione dei vincoli di integrità referenziale tramite Foreign Keys.
- **tests/**: Suite di 37 test automatici sviluppati con Pytest per verificare le funzionalità applicative, l'autenticazione, i controlli di autorizzazione e le operazioni sul database mediante database temporanei isolati.
- **requirements.txt**: Definizione delle dipendenze software e delle relative versioni, finalizzata alla riproducibilità dell'ambiente applicativo e di testing.
- **.gitignore**: Configurazione delle esclusioni dal versionamento Git per evitare l'inclusione del database locale, dei file ausiliari SQLite, dell'ambiente virtuale, delle cache e dei file `.env`.

### Flusso applicativo

```text
main.py
    |
    +-- database.py: inizializzazione SQLite
    |
    +-- menu.py: autenticazione e autorizzazione
            |
            +-- utenti.py: gestione account
            +-- ruoli.py: gestione ruoli
            +-- server.py: gestione inventario
                    |
                    +-- database.py / SQLite
```

I tre moduli gestionali utilizzano le connessioni fornite da `database.py` per accedere ai dati persistenti.

## Tecnologie utilizzate (Technology Stack)

| Tecnologia | Ambito di utilizzo |
| --- | --- |
| Python 3.14 | Logica applicativa, gestione dati, validazione degli input e automazione dei test |
| SQLite / sqlite3 | Database relazionale, persistenza, operazioni CRUD e query parametrizzate |
| Werkzeug | Generazione e verifica degli hash delle password |
| ipaddress | Validazione e normalizzazione degli indirizzi IPv4 e IPv6 |
| getpass | Inserimento delle password senza visualizzazione nel terminale |
| pathlib | Gestione del percorso del database locale |
| Pytest | Testing automatizzato e isolamento dei dati di test |
| pip-audit | Analisi delle vulnerabilità note nelle dipendenze Python |
| Git | Controllo delle versioni e gestione del codice sorgente |
| venv | Isolamento dell'ambiente Python e delle dipendenze |
| Visual Studio Code | Ambiente di sviluppo, debugging e terminale integrato |
| Windows 11 / PowerShell | Sistema operativo e ambiente di esecuzione dei comandi di sviluppo |

## Funzionalità implementate (Core Features)

- **Autenticazione degli utenti (Authentication)**: Sistema di login basato su email e password, verifica delle credenziali tramite hashing e gestione dei tentativi di accesso con credenziali non valide.
- **Gestione degli utenti (User Management)**: Operazioni CRUD, validazione dei dati e delle credenziali, prevenzione delle email duplicate e associazione degli utenti ai rispettivi ruoli.
- **Gestione dei ruoli (Role Management)**: Operazioni CRUD, prevenzione delle duplicazioni, protezione dei ruoli predefiniti e controllo delle associazioni tra utenti e ruoli.
- **Controllo degli accessi (Role-Based Access Control - RBAC)**: Differenziazione dei privilegi dei sei ruoli `admin`, `user`, `tecnico`, `sysadmin`, `netadmin` e `soc_analyst`, verifica delle autorizzazioni e restrizione dell'accesso ai menu applicativi non consentiti.
- **Gestione dell'inventario dei server (Server Inventory Management)**: Operazioni CRUD con registrazione del nome identificativo del server, dell'indirizzo IP, del sistema operativo e dello stato operativo.
- **Validazione degli indirizzi IP (IP Address Validation)**: Controlli sul formato e normalizzazione degli indirizzi IPv4 e IPv6, rifiuto degli indirizzi non validi e prevenzione delle duplicazioni.
- **Gestione degli indirizzi IP (IP Address Management - IPAM)**: Funzione dedicata `modifica_ip_server(id, ip)` per aggiornare esclusivamente il campo IP di un server esistente, senza modificare nome, sistema operativo o stato.
- **Gestione dello stato operativo (Server Status Management)**: Consultazione e aggiornamento manuale dello stato registrato dei server da parte dei ruoli autorizzati.
- **Persistenza e integrità dei dati (Data Persistence and Integrity)**: Memorizzazione permanente delle informazioni mediante SQLite e definizione dei vincoli PRIMARY KEY, FOREIGN KEY, UNIQUE e NOT NULL.
- **Gestione degli errori (Exception Handling)**: Gestione delle operazioni non valide e degli errori SQLite attraverso eccezioni e messaggi informativi nell'interfaccia CLI.

## Ruoli e autorizzazioni (Roles and Permissions)

- **admin (Administrator)**: Ruolo amministrativo dotato di privilegi completi a livello applicativo per la gestione degli utenti, dei ruoli, dell'inventario dei server e del relativo stato operativo.
- **user (Standard User)**: Ruolo con privilegi limitati, autorizzato esclusivamente alla consultazione e alla ricerca dei server, senza accesso alle operazioni di modifica o alle funzionalità amministrative.
- **tecnico (IT Technician)**: Ruolo operativo con privilegi intermedi, autorizzato alla consultazione, alla ricerca e all'aggiornamento manuale dello stato dei server, senza accesso alle funzionalità amministrative.
- **sysadmin (System Administrator)**: Ruolo dedicato alla gestione completa dell'inventario: aggiunta, visualizzazione, ricerca, modifica, eliminazione e aggiornamento dello stato dei server. Non gestisce utenti o ruoli.
- **netadmin (Network Administrator)**: Ruolo dedicato alla consultazione e alla ricerca dei server e alla modifica esclusiva degli indirizzi IP. Non può aggiungere o eliminare server, modificare gli altri campi o amministrare utenti e ruoli.
- **soc_analyst (SOC Analyst)**: Ruolo di sola consultazione dell'inventario, utile per l'identificazione degli asset informatici. Non modifica i dati e non accede alle funzioni amministrative. Il monitoraggio degli eventi di sicurezza non è ancora implementato.

### Matrice delle autorizzazioni (Permission Matrix)

| Operazione | admin | user | tecnico | sysadmin | netadmin | soc_analyst |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Gestione utenti | Sì | No | No | No | No | No |
| Gestione ruoli | Sì | No | No | No | No | No |
| Aggiunta server | Sì | No | No | Sì | No | No |
| Visualizzazione server | Sì | Sì | Sì | Sì | Sì | Sì |
| Ricerca server | Sì | Sì | Sì | Sì | Sì | Sì |
| Modifica completa dei dati del server | Sì | No | No | Sì | No | No |
| Modifica dell'indirizzo IP | Sì | No | No | Sì | Sì | No |
| Eliminazione server | Sì | No | No | Sì | No | No |
| Aggiornamento dello stato operativo | Sì | No | Sì | Sì | No | No |

L'amministratore può aggiornare lo stato e l'indirizzo IP mediante la modifica dei dati del server. Il System Administrator dispone anche di un'operazione dedicata allo stato; il tecnico può modificare esclusivamente lo stato. Il Network Administrator dispone di un'operazione dedicata esclusivamente all'indirizzo IP. I ruoli personalizzati possono essere registrati nel database, ma non dispongono di menu o autorizzazioni operative dedicate nella versione attuale.

## Inventario dei server di laboratorio (IT Asset Inventory)

La convenzione di denominazione adottata è `LABNET-<FUNZIONE>-<NUMERO>`, per distinguere in modo coerente gli asset secondo la loro destinazione d'uso.

| Hostname | Indirizzo IPv4 | Sistema operativo | Stato registrato | Funzione prevista |
| --- | --- | --- | --- | --- |
| `LABNET-WEB-01` | `192.168.1.10` | Ubuntu Server | Online | Web Server |
| `LABNET-DB-01` | `192.168.1.20` | Debian | Online | Database Server |
| `LABNET-DNS-01` | `192.168.105.130` | Ubuntu Server | Online | DNS Server |
| `LABNET-SOC-01` | `192.168.105.131` | Ubuntu Server | Online | Security Monitoring Server |

Destinazioni d'uso previste per l'infrastruttura di laboratorio:

- **Web Server:** Nginx, applicazioni Flask, HTTP/HTTPS e TLS.
- **Database Server:** PostgreSQL, gestione dei dati e backup.
- **DNS Server:** risoluzione dei nomi e gestione DNS, ad esempio mediante BIND9.
- **Security Monitoring Server:** Wazuh, SIEM e analisi dei log.

I quattro server sono record di un inventario simulato, non quattro macchine virtuali operative. Le tecnologie elencate indicano destinazioni d'uso future, non servizi installati o verificati da Labnet. Lo stato `Online` è assegnato manualmente e non attesta la raggiungibilità effettiva del server. Gli indirizzi sono esempi di indirizzamento privato di laboratorio. Il database locale non viene distribuito nel repository: in una nuova installazione l'inventario dovrà essere popolato tramite i menu autorizzati.

### Gestione degli indirizzi IPv4 e IPv6

La funzione `modifica_ip_server()` valida e normalizza l'indirizzo tramite `ipaddress`, verifica l'esistenza del server e impedisce l'assegnazione di un indirizzo già registrato per un altro server. Le modifiche sono effettuate nel database SQLite, non sulle interfacce di rete delle macchine.

| Caso | Esempio | Comportamento atteso |
| --- | --- | --- |
| Modifica IPv4 | `192.168.1.50` → `192.168.1.60` | Aggiornamento del solo IP |
| Normalizzazione IPv6 | `fd00:0:0::10` → `fd00::10` | Memorizzazione in forma compressa |
| Indirizzo duplicato | IP già associato a un altro server | Rifiuto della modifica |
| Indirizzo non valido | `999.168.1.50` | Rifiuto della modifica |
| Indirizzo vuoto | Stringa vuota | Rifiuto della modifica |
| Server inesistente | ID non presente | Rifiuto della modifica |

Il modello attuale registra un solo indirizzo IP per server, IPv4 oppure IPv6. Non implementa la gestione simultanea di più interfacce, indirizzi dual-stack, subnet o VLAN.

## Sicurezza applicativa (Application Security)

- **Password Hashing**: Protezione delle password mediante `generate_password_hash()` e `check_password_hash()` di Werkzeug, evitando la conservazione delle password in chiaro nel database.
- **Secure Password Input**: Utilizzo di `getpass` per nascondere la digitazione delle password durante l'autenticazione e la creazione degli account utente.
- **Authentication Security**: Verifica delle credenziali e utilizzo di messaggi di errore generici per ridurre la divulgazione di informazioni sull'esistenza degli account.
- **Authorization Security (RBAC)**: Verifica dei privilegi a livello dei menu CLI e negazione degli accessi non autorizzati, secondo il principio del privilegio minimo (Principle of Least Privilege).
- **SQL Injection Prevention**: Utilizzo di query parametrizzate con placeholder `?` per separare le istruzioni SQL dai valori forniti dagli utenti.
- **Input Validation**: Verifica dei campi obbligatori, controllo di base del formato email, validazione degli indirizzi IP e controllo dell'esistenza dei record associati.
- **Data Integrity**: Vincoli di unicità, chiavi primarie, chiavi esterne e controlli applicativi per prevenire associazioni non valide e la rimozione dei ruoli assegnati agli utenti.
- **Role Protection**: Protezione di tutti e sei i ruoli predefiniti contro la modifica e l'eliminazione.
- **Dependency Security**: Analisi delle vulnerabilità note nelle dipendenze Python mediante pip-audit e applicazione degli aggiornamenti correttivi.
- **Sensitive Data Protection**: Esclusione del database locale, dei relativi file ausiliari SQLite e dei file `.env` dal versionamento Git per ridurre il rischio di pubblicazione accidentale di informazioni riservate.
- **Repository Security**: Controllo dei file tracciati, revisione delle esclusioni e ricerca preliminare di possibili credenziali nel codice Python e nel commit iniziale mediante `git grep`.

Le autorizzazioni sono applicate a livello dei menu CLI, non direttamente nel database o in ogni funzione gestionale. L'esclusione tramite `.gitignore` non sostituisce la protezione del database mediante permessi del filesystem e non rimuove eventuali dati già inseriti nella cronologia Git.

## Database relazionale (Database Schema)

Il database `archivio_server.db` viene generato localmente all'avvio o mediante inizializzazione esplicita. Lo schema è composto da tre tabelle:

| Tabella | Campi | Vincoli principali |
| --- | --- | --- |
| `ruoli` | `id`, `nome` | PRIMARY KEY su `id`, UNIQUE su `nome` |
| `utenti` | `id`, `username`, `email`, `password`, `ruolo_id` | PRIMARY KEY su `id`, UNIQUE su `email`, FOREIGN KEY su `ruolo_id` |
| `server` | `id`, `nome`, `ip`, `sistema`, `stato` | PRIMARY KEY su `id`, UNIQUE su `ip` |

I campi non identificativi sono definiti con il vincolo NOT NULL. La colonna `password` contiene l'hash della password, non il valore in chiaro. La relazione tra `ruoli` e `utenti` è di tipo uno-a-molti (1:N): ogni utente è associato a un ruolo, che può essere assegnato a più utenti.

La configurazione documentata del livello di connessione prevede l'abilitazione delle chiavi esterne SQLite mediante `PRAGMA foreign_keys = ON`; tale impostazione va mantenuta e verificata nelle future revisioni del modulo `database.py`. I sei ruoli predefiniti sono inizializzati da `crea_tabelle()`; in un database nuovo corrispondono agli ID 1–6 nell'ordine `admin`, `user`, `tecnico`, `sysadmin`, `netadmin`, `soc_analyst`.

## Testing e analisi delle vulnerabilità (Testing and Vulnerability Assessment)

### Testing automatizzato

La suite Pytest verifica le principali operazioni gestionali e i controlli di accesso. I test che utilizzano il database operano su file SQLite temporanei mediante `tmp_path` e `monkeypatch`, evitando modifiche ai dati applicativi reali.

| File di test | Ambito | Test superati |
| --- | --- | :---: |
| `tests/test_utenti.py` | CRUD, email duplicate e autenticazione | 7/7 |
| `tests/test_ruoli.py` | CRUD, ruoli duplicati, presenza e protezione dei sei ruoli predefiniti | 8/8 |
| `tests/test_server.py` | CRUD, stato operativo, modifica IPv4/IPv6, normalizzazione e validazione IP | 13/13 |
| `tests/test_autorizzazioni.py` | Negazione dell'accesso ai menu non autorizzati, inclusi i tre nuovi ruoli | 9/9 |
| **Totale** | **Suite di test automatizzati** | **37/37** |

Risultato dell'ultima esecuzione confermata nell'ambiente di sviluppo locale il 16 dicembre 2026: **37 test superati su 37**, anche dopo la rimozione delle importazioni inutilizzate. La suite è cresciuta da 28 a 37 test mediante l'aggiunta di sei test IPAM e tre test di accesso ai nuovi menu. Il risultato riguarda i casi di test implementati e non rappresenta una misura della copertura complessiva del codice.

Per eseguire i test dalla cartella principale del progetto:

```powershell
python -m pytest -v
```

### Collaudo manuale dei nuovi ruoli

| Ruolo | Controlli manuali superati | Ambito |
| --- | :---: | --- |
| System Administrator | 11/11 | Gestione inventario, ricerca, stato, validazione IP e accesso al menu |
| Network Administrator | 13/13 | Autenticazione, consultazione, IPv4/IPv6, rifiuto di IP duplicati o non validi, uscita e accesso al menu |
| SOC Analyst | 9/9 | Autenticazione, consultazione, ricerca, gestione delle scelte, uscita e accesso al menu |

I controlli manuali sono riferiti agli scenari esercitati durante lo sviluppo. I test RBAC verificano in particolare il blocco dell'accesso ai menu nei casi previsti, non tutte le possibili combinazioni di ruolo o l'accesso diretto alle funzioni gestionali.

### Analisi delle dipendenze (Dependency Vulnerability Assessment)

Durante lo sviluppo è stata eseguita un'analisi delle dipendenze Python tramite pip-audit. La scansione iniziale ha rilevato una vulnerabilità nota associata a pip. Dopo l'aggiornamento del pacchetto, una nuova scansione ha restituito il risultato `No known vulnerabilities found`.

È stato inoltre verificato il rispetto dei requisiti delle dipendenze tramite `pip check`, con risultato `No broken requirements found`. Entrambi i controlli sono stati ripetuti con esito positivo il 16 dicembre 2026.

Per ripetere il controllo nell'ambiente virtuale:

```powershell
python -m pip check
python -m pip install pip-audit
python -m pip_audit
```

pip-audit è uno strumento di verifica utilizzato separatamente dalle dipendenze applicative. L'esito delle scansioni dipende dalle versioni installate e dalle vulnerabilità conosciute al momento del controllo.

### Verifica manuale di sicurezza

È stato eseguito un test manuale di SQL Injection sul sistema di login utilizzando credenziali di prova. Il tentativo è stato respinto con il messaggio `Email o password non valide.`.

L'esito documenta il comportamento nello specifico scenario verificato; non costituisce una certificazione di sicurezza o un penetration test completo.

### Revisione del codice e del repository

| Controllo | Risultato durante lo sviluppo |
| --- | --- |
| `git diff --check HEAD` | Segnalazioni di formattazione risolte nel controllo effettuato |
| Revisione delle importazioni di `menu.py` | Rimosse due importazioni inutilizzate; test successivi superati |
| `git ls-files` e `git status --ignored --short` | Database locale, ambiente virtuale e cache non tracciati; esclusioni verificate |
| Ricerca di parole chiave relative alle credenziali con `git grep` | Nessuna credenziale reale rilevata nei risultati del codice Python e del commit iniziale |

Le verifiche costituiscono controlli preliminari di qualità e sicurezza, non una scansione completa dei segreti né un audit di sicurezza indipendente.

## Installazione e configurazione (Installation and Setup)

### Prerequisiti

- Python 3.14 (versione utilizzata durante lo sviluppo).
- Windows 11 e PowerShell per riprodurre l'ambiente di sviluppo originale.
- Git, se si desidera utilizzare il versionamento del codice.
- Visual Studio Code o un altro editor di testo.

### 1. Configurazione dell'ambiente virtuale

Aprire la cartella principale del progetto, contenente `main.py` e `requirements.txt`, e utilizzare il terminale PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Installazione delle dipendenze

```powershell
python -m pip install -r requirements.txt
```

### 3. Inizializzazione del database

```powershell
python database.py
```

Il comando crea le tabelle e inizializza i sei ruoli predefiniti (`admin`, `user`, `tecnico`, `sysadmin`, `netadmin`, `soc_analyst`) se non sono già presenti. Non crea automaticamente account utente o server.

### 4. Creazione del primo account amministrativo

Questa procedura è necessaria soltanto per una nuova installazione con database appena inizializzato e senza account amministrativi. Avviare la console interattiva Python dal terminale:

```powershell
python
```

All'interno della console Python (`>>>`), eseguire le seguenti istruzioni una alla volta:

```python
from utenti import aggiungi_utente
from ruoli import cerca_ruolo
from getpass import getpass
ruolo_admin = cerca_ruolo("admin")[0][0]
aggiungi_utente("admin", "admin@example.com", getpass("Scegli una password: "), ruolo_admin)
exit()
```

L'indirizzo email è un esempio per un ambiente di laboratorio. Utilizzare una password robusta e personale, senza inserirla nel codice sorgente o nel repository. La funzione `aggiungi_utente()` memorizza l'hash della password.

### 5. Avvio dell'applicativo

```powershell
python main.py
```

Inserire email e password dell'account creato. Il gestionale apre il menu corrispondente al ruolo assegnato.

### 6. Popolamento facoltativo dell'inventario

Dopo il primo accesso, utilizzare il menu amministrativo per creare gli account dei ruoli necessari e aggiungere i quattro server di esempio riportati nella sezione Inventario dei server di laboratorio. In alternativa, un account `sysadmin` può gestire l'inventario. I nomi degli account e le relative credenziali sono scelti localmente e non sono distribuiti con il codice.

### 7. Esecuzione dei test

```powershell
python -m pytest -v
```

Al termine delle attività, è possibile disattivare l'ambiente virtuale con il comando `deactivate`.

## Struttura del repository (Repository Structure)

```text
Labnet/
├── main.py
├── menu.py
├── utenti.py
├── ruoli.py
├── server.py
├── database.py
├── requirements.txt
├── .gitignore
├── README.md
└── tests/
    ├── test_utenti.py
    ├── test_ruoli.py
    ├── test_server.py
    └── test_autorizzazioni.py
```

Il database `archivio_server.db`, i file ausiliari corrispondenti a `archivio_server.db-*`, l'ambiente virtuale `venv/`, le cache Python `__pycache__/` e `.pytest_cache/` e i file `.env` sono esclusi dal versionamento mediante `.gitignore`. Non fanno parte dei file sorgente da distribuire.

## Competenze tecniche applicate (Technical Skills)

| Area professionale | Competenze applicate |
| --- | --- |
| Python Development | Programmazione modulare, funzioni, gestione delle eccezioni e CLI |
| System Administration | Gestione delle utenze applicative, dei ruoli, dell'inventario IT e degli stati operativi registrati |
| Networking | Indirizzamento IPv4 e IPv6, IPAM, validazione e normalizzazione IP, prevenzione delle duplicazioni |
| Database Management | SQLite, SQL, CRUD, schema relazionale e integrità referenziale |
| Cybersecurity | Password hashing, autenticazione, RBAC, privilegio minimo, query parametrizzate, analisi delle dipendenze e revisione preliminare delle credenziali |
| SOC / Asset Management | Consultazione in sola lettura dell'inventario e identificazione degli asset; preparazione alla futura integrazione con strumenti SIEM |
| Software Quality Assurance | Pytest, test funzionali, test delle autorizzazioni e regression testing |
| Development Environment | Git, venv, gestione delle dipendenze, PowerShell e Visual Studio Code |

## Limiti attuali e sviluppi futuri (Roadmap)

Labnet è un progetto di laboratorio destinato all'apprendimento e alla documentazione delle competenze tecniche. Nella versione attuale, l'inventario contiene dati registrati manualmente: lo stato dei server non è rilevato in tempo reale e l'applicativo non esegue connessioni ai server gestiti. Non è previsto un sistema di autenticazione multifattore, limitazione dei tentativi di login o cifratura del database. Il ruolo SOC Analyst non analizza ancora log o eventi reali. Il controllo RBAC è limitato ai menu CLI; prima di una distribuzione in produzione sono necessari ulteriori controlli di autorizzazione, hardening e verifiche di sicurezza.

Gli sviluppi previsti, non ancora implementati, comprendono:

- Integrazione con una macchina virtuale Ubuntu Server per eseguire verifiche reali sull'infrastruttura di laboratorio.
- Monitoraggio della raggiungibilità dei server e verifica delle porte TCP.
- Aggiornamento automatico dello stato operativo in base ai controlli di rete.
- Sviluppo di un'interfaccia web mediante Flask.
- Deployment dell'applicativo e dell'interfaccia web su una macchina virtuale Ubuntu Server.
- Integrazione progressiva dei servizi di laboratorio e degli strumenti di monitoraggio della sicurezza, incluso Wazuh.
- Introduzione di logging, audit trail e report delle attività.
- Estensione dei test automatici, dei controlli di sicurezza e delle autorizzazioni a livello della logica gestionale.

## Finalità professionale

Labnet è stato sviluppato come progetto pratico di portfolio per consolidare e dimostrare competenze trasversali nell'ambito della sistemistica informatica, del networking, della cybersecurity e dello sviluppo Python, con particolare riferimento ai profili Junior System & Network Administrator e IT Infrastructure Technician.
