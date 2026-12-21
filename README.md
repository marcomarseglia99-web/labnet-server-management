# Labnet - Gestionale Server Informatici

**Python 3.14 | Flask | SQLite | HTML, CSS e Jinja2 | CLI | RBAC | IPAM | Audit Log | Pytest | Application Security**

**Stato del progetto (21 dicembre 2026):** versione CLI e interfaccia web implementate e collaudate. Sei ruoli predefiniti, quattro server simulati nell'inventario locale e **77 casi di test automatici superati su 77**.

Labnet è un applicativo gestionale sviluppato in Python con architettura modulare, interfaccia a riga di comando (CLI), interfaccia web Flask e database relazionale SQLite. È progettato per la gestione centralizzata di utenti, ruoli, autorizzazioni, inventario dei server informatici e registro delle attività applicative.

Il progetto nasce con l'obiettivo di integrare competenze di programmazione Python, amministrazione dei sistemi informatici, networking e cybersecurity, applicando principi di autenticazione, controllo degli accessi basato sui ruoli (RBAC), integrità dei dati e testing automatizzato.

## Obiettivi del progetto

- Sviluppare un gestionale modulare per l'amministrazione di utenti e risorse informatiche.
- Implementare autenticazione, differenziazione dei privilegi e protezione delle credenziali.
- Gestire l'inventario dei server attraverso dati strutturati e persistenti.
- Realizzare un'interfaccia web che riutilizzi la logica applicativa della CLI.
- Registrare accessi, operazioni ed esiti tramite un Audit Log.
- Applicare tecniche di validazione degli input, sicurezza applicativa e testing automatizzato.
- Predisporre una base applicativa per la futura integrazione con infrastrutture Linux e strumenti di monitoraggio della rete.

## Architettura software

Labnet adotta un'architettura modulare basata sul principio della Separation of Concerns (SoC): le interfacce CLI e web sono distinte dai moduli gestionali e dal livello di persistenza dei dati.

| Componente | Responsabilità |
| --- | --- |
| `main.py` | Entry point CLI, inizializzazione del database e avvio del flusso di autenticazione. |
| `menu.py` | Menu CLI dedicati ai sei ruoli, autenticazione e controlli di accesso. |
| `app.py` | Applicazione Flask, route GET e POST, sessioni, autenticazione web, protezione CSRF, autorizzazioni, gestione delle risposte HTTP e visualizzazione dei template. |
| `utenti.py` | CRUD degli utenti, validazione, verifica delle credenziali e hashing delle password. |
| `ruoli.py` | CRUD dei ruoli, protezione dei ruoli predefiniti e integrità delle associazioni tra utenti e ruoli. |
| `server.py` | CRUD dell'inventario, validazione IPv4/IPv6, prevenzione delle duplicazioni, modifica dedicata dell'IP e dello stato. |
| `audit_log.py` | Registrazione e consultazione degli eventi applicativi e degli esiti delle operazioni. |
| `database.py` | Inizializzazione dello schema relazionale SQLite, connessioni e vincoli di integrità. |
| `templates/` | Template HTML/Jinja2, layout comune, pagine di login, dashboard, gestione utenti, ruoli, server, Audit Log ed errori HTTP. |
| `static/style.css` | Stile grafico dell'interfaccia web, tema scuro, schede, tabelle, moduli e adattamento della disposizione allo spazio disponibile. |
| `tests/` | Test funzionali, database temporanei isolati, test Flask e autorizzazioni; 77 casi di test complessivi. |
| `requirements.txt` | Dipendenze software e versioni dichiarate. |
| `.gitignore` | Esclusione dei dati locali, file ausiliari SQLite, ambiente virtuale, cache e file `.env`. |

### Flusso applicativo

```text
Interfaccia CLI                     Interfaccia web
main.py                             Browser
    |                                  |
menu.py                             app.py (Flask)
    |                                  |
    |                           templates/ + static/
    |                                  |
    +--------------+-------------------+
                   |
         Autenticazione e RBAC
                   |
        +----------+----------+------------+
        |          |          |            |
     utenti.py  ruoli.py   server.py   audit_log.py
        |          |          |            |
        +----------+----------+------------+
                   |
               database.py
                   |
                 SQLite
```

La rappresentazione è concettuale: i moduli gestionali sono condivisi dalle interfacce, mentre i controlli di autenticazione e autorizzazione sono applicati nei rispettivi flussi CLI e web.

## Tecnologie utilizzate (Technology Stack)

| Tecnologia | Ambito di utilizzo |
| --- | --- |
| Python 3.14 | Logica applicativa, gestione dati, validazione e automazione dei test |
| Flask 3.1.3 | Applicazione web, routing HTTP, sessioni, moduli, template e risposte |
| HTML5, CSS3 | Struttura e presentazione delle pagine web |
| Jinja2 | Template dinamici, ereditarietà dei layout, cicli e condizioni |
| SQLite / sqlite3 | Persistenza relazionale, operazioni CRUD e query parametrizzate |
| Werkzeug 3.1.9 | Generazione e verifica degli hash delle password |
| MarkupSafe 3.0.4 | Gestione sicura del markup utilizzata dalle dipendenze web |
| ipaddress | Validazione e normalizzazione degli indirizzi IPv4 e IPv6 |
| secrets | Generazione di token e confronto dei token CSRF |
| getpass | Inserimento delle password senza visualizzazione nel terminale |
| pathlib | Gestione dei percorsi dei file locali |
| Pytest 9.2.0 | Test funzionali, parametrizzazione, fixture e isolamento dei dati |
| pip-audit | Analisi delle vulnerabilità note nelle dipendenze Python |
| Git / GitHub | Versionamento e documentazione del progetto |
| venv | Isolamento dell'ambiente Python e delle dipendenze |
| Visual Studio Code | Sviluppo, debugging e terminale integrato |
| Windows 11 / PowerShell | Ambiente utilizzato per lo sviluppo e il collaudo locale |

Le versioni dichiarate in `requirements.txt` sono Flask 3.1.3, MarkupSafe 3.0.4, Werkzeug 3.1.9 e Pytest 9.2.0. Pip risolve le ulteriori dipendenze necessarie.

## Funzionalità implementate (Core Features)

- **Autenticazione degli utenti (Authentication):** login mediante email e password, verifica delle credenziali tramite hashing e gestione dei tentativi di accesso non validi.
- **Sessioni web e logout:** identificazione dell'utente autenticato, controllo dell'account e del ruolo effettivo nel database a ogni richiesta applicativa protetta e disconnessione.
- **Gestione degli utenti (User Management):** operazioni CRUD, validazione dei dati, prevenzione delle email duplicate e associazione degli utenti ai rispettivi ruoli.
- **Gestione dei ruoli (Role Management):** operazioni CRUD, prevenzione delle duplicazioni, protezione dei ruoli predefiniti e controllo delle associazioni tra utenti e ruoli.
- **Controllo degli accessi (RBAC):** differenziazione dei privilegi dei sei ruoli, menu dedicati nella CLI, navigazione web coerente con il ruolo e controlli delle autorizzazioni nel backend Flask.
- **Inventario dei server (Server Inventory Management):** creazione, consultazione, ricerca, modifica ed eliminazione dei record dei server.
- **Validazione IP:** controllo e normalizzazione degli indirizzi IPv4 e IPv6, rifiuto degli indirizzi non validi e prevenzione delle duplicazioni.
- **Gestione degli indirizzi IP (IPAM):** aggiornamento dedicato del solo campo IP di un server esistente, senza modificare gli altri dati.
- **Gestione dello stato operativo:** consultazione e aggiornamento manuale degli stati `Online`, `Offline` e `Maintenance` da parte dei ruoli autorizzati.
- **Dashboard:** riepilogo del numero totale di server e della distribuzione per stato, compresi eventuali altri stati.
- **Audit Log:** registrazione e consultazione di accessi, disconnessioni, operazioni amministrative e altri eventi applicativi con relativo esito.
- **Persistenza e integrità dei dati:** memorizzazione mediante SQLite e applicazione dei vincoli PRIMARY KEY, FOREIGN KEY, UNIQUE e NOT NULL nelle tabelle gestionali.
- **Gestione degli errori:** messaggi informativi nella CLI, notifiche web mediante `flash()` e pagine di errore HTTP dedicate.

## Interfaccia web Flask

L'interfaccia web riprende le funzionalità del gestionale da terminale, con una grafica coerente, tema scuro e navigazione condizionata dal ruolo.

| Pagina | Funzione |
| --- | --- |
| Login | Autenticazione con email e password; modulo protetto da token CSRF. |
| Dashboard | Schede riepilogative per server totali, online, offline, in manutenzione e altri stati. |
| Utenti | Ricerca, inserimento, modifica ed eliminazione degli account; riservata agli amministratori. |
| Ruoli | Consultazione e gestione dei ruoli; riservata agli amministratori. |
| Server | Inventario, ricerca per nome e azioni disponibili in base al ruolo. |
| Audit Log | Tabella degli eventi registrati, riservata ai ruoli autorizzati. |
| Errori | Visualizzazione delle pagine di errore, come richieste non valide e accessi vietati. |

### Route principali

| Metodo | Route | Funzione |
| --- | --- | --- |
| GET / POST | `/login` | Visualizzazione del modulo e autenticazione |
| GET | `/` | Dashboard |
| GET | `/utenti` | Gestione e ricerca degli utenti |
| GET | `/ruoli` | Gestione e ricerca dei ruoli |
| GET | `/server` | Consultazione e ricerca dell'inventario |
| POST | `/server/<int:id>/modifica` | Modifica completa di un server |
| POST | `/server/<int:id>/stato` | Modifica del solo stato |
| POST | `/server/<int:id>/ip` | Modifica del solo indirizzo IP |
| GET | `/audit-log` | Consultazione del registro attività |

Sono inoltre presenti route POST per le altre operazioni gestionali e il logout. Le route che modificano i dati sono soggette ai controlli CSRF e alle autorizzazioni del backend.

## Ruoli e autorizzazioni (Roles and Permissions)

- **admin (Administrator):** gestione completa degli utenti, dei ruoli, dell'inventario dei server e consultazione dell'Audit Log.
- **user (Standard User):** accesso alla dashboard, consultazione e ricerca dei server in sola lettura.
- **tecnico (IT Technician):** consultazione e ricerca dei server, aggiornamento manuale del solo stato operativo.
- **sysadmin (System Administrator):** gestione completa dell'inventario dei server, modifica dei dati, IP e stato, consultazione dell'Audit Log. Non amministra utenti e ruoli.
- **netadmin (Network Administrator):** consultazione e ricerca dei server, modifica esclusiva degli indirizzi IP e consultazione dell'Audit Log. Non può modificare lo stato né aggiungere o eliminare server.
- **soc_analyst (SOC Analyst):** accesso alla dashboard, all'inventario in sola lettura e all'Audit Log per consultare le attività registrate nell'applicazione. Non modifica i dati e non accede alle funzioni amministrative.

### Matrice delle autorizzazioni web (Permission Matrix)

| Operazione | admin | user | tecnico | sysadmin | netadmin | soc_analyst |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Dashboard | Sì | Sì | Sì | Sì | Sì | Sì |
| Gestione utenti | Sì | No | No | No | No | No |
| Gestione ruoli | Sì | No | No | No | No | No |
| Aggiunta server | Sì | No | No | Sì | No | No |
| Visualizzazione server | Sì | Sì | Sì | Sì | Sì | Sì |
| Ricerca server | Sì | Sì | Sì | Sì | Sì | Sì |
| Modifica completa del server | Sì | No | No | Sì | No | No |
| Modifica indirizzo IP | Sì | No | No | Sì | Sì | No |
| Eliminazione server | Sì | No | No | Sì | No | No |
| Modifica stato operativo | Sì | No | Sì | Sì | No | No |
| Consultazione Audit Log | Sì | No | No | Sì | Sì | Sì |

La matrice descrive le autorizzazioni dell'interfaccia web. La visualizzazione condizionata dei menu e dei pulsanti è accompagnata da controlli lato backend sulle operazioni protette. I ruoli personalizzati possono essere registrati nel database, ma non dispongono di autorizzazioni operative dedicate nella versione attuale.

## Inventario dei server di laboratorio (IT Asset Inventory)

La convenzione di denominazione è `LABNET-<FUNZIONE>-<NUMERO>`.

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

I quattro server sono record di un inventario simulato, non quattro macchine virtuali operative. Le destinazioni d'uso indicate non rappresentano servizi installati o verificati da Labnet. Lo stato `Online` è assegnato manualmente e non attesta la raggiungibilità effettiva del server. Gli indirizzi sono esempi privati di laboratorio; le modifiche sono effettuate nel database, non sulle interfacce di rete delle macchine.

Il database locale non viene distribuito nel repository. In una nuova installazione l'inventario dovrà essere popolato attraverso le funzioni autorizzate.

### Gestione degli indirizzi IPv4 e IPv6

La funzione `modifica_ip_server()` valida e normalizza l'indirizzo tramite `ipaddress`, verifica l'esistenza del server e impedisce l'assegnazione di indirizzi già registrati per altri server.

| Caso | Esempio | Comportamento atteso |
| --- | --- | --- |
| Modifica IPv4 | `192.168.1.50` → `192.168.1.60` | Aggiornamento del solo IP |
| Normalizzazione IPv6 | `fd00:0:0::10` → `fd00::10` | Memorizzazione in forma compressa |
| IP duplicato | IP associato a un altro server | Rifiuto della modifica |
| IP non valido | `999.168.1.50` | Rifiuto della modifica |
| IP vuoto | Stringa vuota | Rifiuto della modifica |
| Server inesistente | ID non presente | Rifiuto della modifica |

Il modello registra un solo indirizzo IP per server, IPv4 oppure IPv6. Non implementa la gestione simultanea di più interfacce, indirizzi dual-stack, subnet o VLAN.

## Audit Log

Il modulo `audit_log.py` gestisce il registro persistente delle attività applicative. L'interfaccia web visualizza gli eventi recenti in ordine decrescente, con le seguenti informazioni:

| Informazione | Significato |
| --- | --- |
| ID | Identificativo dell'evento |
| Data e ora | Timestamp registrato in UTC |
| Utente | Identità associata all'evento |
| Ruolo | Ruolo associato al momento dell'operazione |
| Azione | Operazione registrata |
| Dettagli | Descrizione dell'evento |
| Esito | `Success` oppure `Failed` |

Tra gli eventi registrati figurano login web riusciti e falliti, logout, creazione, modifica ed eliminazione dei server, modifica dello stato, modifica dell'IP e tentativi di accesso non autorizzato.

Sono stati verificati manualmente anche la consultazione del registro da parte del Network Administrator e del SOC Analyst e la presenza degli eventi di autenticazione e delle operazioni sui server durante il collaudo, incluse la modifica e il ripristino di un indirizzo IP e le operazioni su un server temporaneo.

L'Audit Log è un registro delle attività di Labnet: non raccoglie in tempo reale i log delle macchine gestite, non è un SIEM e non è progettato come archivio immutabile o sistema di conservazione forense.

## Sicurezza applicativa (Application Security)

- **Password Hashing:** protezione delle password mediante `generate_password_hash()` e `check_password_hash()` di Werkzeug; le password degli account non sono memorizzate in chiaro.
- **Secure Password Input:** utilizzo di `getpass` nella CLI per non mostrare la digitazione delle password e campi password dedicati nell'interfaccia web.
- **Authentication Security:** verifica delle credenziali e messaggi generici per le credenziali errate.
- **Session Security:** uso delle sessioni Flask, pulizia della sessione durante il login e la disconnessione, controllo dell'esistenza dell'utente e aggiornamento del ruolo dal database prima delle operazioni protette.
- **Protezione CSRF:** token casuale associato alla sessione, incluso nei moduli POST; rifiuto delle richieste che non superano il confronto dei token con `secrets.compare_digest()` mediante risposta HTTP 400.
- **Authorization Security (RBAC):** separazione dei privilegi, controlli delle autorizzazioni a livello dei menu CLI e delle route web protette; risposta HTTP 403 per gli accessi vietati.
- **SQL Injection Prevention:** utilizzo di query parametrizzate con placeholder `?`.
- **Input Validation:** controllo dei campi obbligatori, formato email, indirizzi IP ed esistenza dei record associati.
- **Data Integrity:** vincoli di unicità, chiavi primarie ed esterne e controlli applicativi sulle associazioni.
- **Role Protection:** protezione dei sei ruoli predefiniti contro modifica ed eliminazione.
- **Security Logging:** registrazione degli eventi applicativi e degli esiti nel registro attività.
- **Dependency Security:** analisi delle vulnerabilità note mediante pip-audit e controllo delle dipendenze installate mediante pip check.
- **Sensitive Data Protection:** esclusione del database locale, dei file ausiliari SQLite e dei file `.env` dal versionamento.

L'applicazione è stata collaudata in un ambiente locale di laboratorio e non è destinata all'esposizione diretta su Internet. Le verifiche effettuate non costituiscono una certificazione di sicurezza. Le autorizzazioni non sono applicate direttamente da SQLite né da ogni singola funzione gestionale: sono applicate nei flussi applicativi previsti.

## Database relazionale (Database Schema)

Il database `archivio_server.db` viene generato localmente all'avvio o mediante inizializzazione esplicita.

### Tabelle gestionali

| Tabella | Campi | Vincoli principali |
| --- | --- | --- |
| `ruoli` | `id`, `nome` | PRIMARY KEY su id; UNIQUE su nome |
| `utenti` | `id`, `username`, `email`, `password`, `ruolo_id` | PRIMARY KEY su id; UNIQUE su email; FOREIGN KEY su ruolo_id |
| `server` | `id`, `nome`, `ip`, `sistema`, `stato` | PRIMARY KEY su id; UNIQUE su ip |

È inoltre presente la struttura di persistenza del registro Audit Log, che conserva identificativo, timestamp, utente, ruolo, azione, dettagli ed esito. Per i nomi esatti delle colonne e i relativi vincoli si rimanda allo schema implementato nei moduli del progetto.

Nelle tabelle gestionali i campi non identificativi sono definiti con NOT NULL. La colonna `password` contiene l'hash della password. La relazione tra `ruoli` e `utenti` è di tipo uno-a-molti (1:N): ogni utente è associato a un ruolo, che può essere assegnato a più utenti.

L'abilitazione delle chiavi esterne SQLite mediante `PRAGMA foreign_keys = ON` deve essere mantenuta e verificata nelle future revisioni del livello di connessione. I sei ruoli predefiniti vengono inizializzati da `crea_tabelle()`; in un nuovo database corrispondono agli ID da 1 a 6 nell'ordine admin, user, tecnico, sysadmin, netadmin e soc_analyst.

## Testing e analisi delle vulnerabilità (Testing and Vulnerability Assessment)

### Testing automatizzato

La suite Pytest verifica le principali operazioni gestionali, l'autenticazione e i controlli di accesso.

I test che utilizzano il database operano su file SQLite temporanei mediante `tmp_path` e `monkeypatch`, evitando modifiche ai dati applicativi reali. I test Flask utilizzano `app.test_client()` per simulare richieste HTTP GET e POST senza avviare un server web.

| File / gruppo | Ambito |
| --- | --- |
| `tests/test_utenti.py` | CRUD degli utenti, email duplicate, autenticazione |
| `tests/test_ruoli.py` | CRUD dei ruoli, ruoli duplicati e protezione dei ruoli predefiniti |
| `tests/test_server.py` | CRUD, stato operativo, modifica IPv4/IPv6, normalizzazione e validazione IP |
| `tests/test_autorizzazioni.py` | Autorizzazioni e accessi ai menu CLI |
| `tests/test_audit_log.py` | Verifica automatizzata del registro delle attività applicative |
| `tests/test_app.py` | Autenticazione web, autorizzazioni, CSRF, accesso all'Audit Log e operazioni sui server |

### Casi di test Flask

| Funzionalità | Casi di test superati |
| --- | ---: |
| Pagina di login e accesso senza autenticazione | 2 |
| Login con credenziali valide e non valide | 2 |
| Accesso alla gestione utenti, consentito e negato | 2 |
| Accesso all'Audit Log per i sei ruoli | 6 |
| Richiesta POST senza token CSRF | 1 |
| Modifica dell'indirizzo IP per i sei ruoli | 6 |
| Modifica dello stato per i sei ruoli | 6 |
| **Totale test Flask** | **25/25** |

I test parametrizzati delle modifiche IP e stato verificano sia il codice HTTP sia il valore finale nel database, assicurando nei casi esaminati che le operazioni consentite modifichino il record e che le operazioni vietate lo lascino invariato.

### Risultato complessivo

| Gruppo | Test superati |
| --- | ---: |
| Suite preesistente (backend e CLI) | 52/52 |
| Nuovi casi di test Flask | 25/25 |
| **Totale** | **77/77** |

Ultima esecuzione complessiva confermata nell'ambiente locale di sviluppo il **21 dicembre 2026**:

```text
77 passed
```

Per eseguire i soli test web:

```powershell
python -m pytest tests/test_app.py -v
```

Per eseguire l'intera suite e i test di regressione:

```powershell
python -m pytest -v
```

Il risultato riguarda i casi di test implementati, non una misurazione della copertura complessiva del codice o una garanzia di assenza di errori.

### Collaudo manuale

Il collaudo delle interfacce CLI e web ha incluso l'accesso con i sei ruoli predefiniti, la consultazione dell'inventario, le funzionalità disponibili in base al ruolo e la verifica delle operazioni autorizzate.

| Ruolo | Ambito del collaudo web |
| --- | --- |
| Administrator | Autenticazione, dashboard, pagine amministrative e gestione delle risorse |
| Standard User | Consultazione e ricerca in sola lettura; accesso amministrativo negato |
| IT Technician | Consultazione e aggiornamento dello stato; scelta fra Online, Offline e Maintenance |
| System Administrator | Aggiunta, modifica ed eliminazione di un server temporaneo |
| Network Administrator | Modifica e ripristino dell'indirizzo IP; consultazione Audit Log |
| SOC Analyst | Inventario in sola lettura e consultazione Audit Log |

I dati di laboratorio modificati durante il collaudo sono stati ripristinati e il server temporaneo è stato eliminato.

### Analisi delle dipendenze (Dependency Vulnerability Assessment)

I controlli eseguiti il 21 dicembre 2026 nell'ambiente virtuale hanno restituito:

| Controllo | Risultato |
| --- | --- |
| `python -m pip_audit` | `No known vulnerabilities found` |
| `python -m pip check` | `No broken requirements found.` |

Per ripetere i controlli:

```powershell
python -m pip check
python -m pip install pip-audit
python -m pip_audit
```

pip-audit è uno strumento di verifica separato dalle dipendenze applicative. Le scansioni dipendono dalle versioni installate e dalle vulnerabilità conosciute al momento del controllo; non garantiscono l'assenza assoluta di vulnerabilità.

### Verifiche di sicurezza e del repository

Durante lo sviluppo della CLI è stato eseguito anche un test manuale di SQL Injection sul login con credenziali di prova. Il tentativo è stato respinto con il messaggio `Email o password non valide.`. Si tratta di uno scenario specifico, non di un penetration test completo.

La revisione precedente del codice ha incluso controlli di formattazione, importazioni inutilizzate, esclusioni Git e ricerca preliminare di possibili credenziali nel codice e nel commit iniziale. Il controllo `git ls-files -ci --exclude-standard` del 21 dicembre 2026 non ha restituito file tracciati corrispondenti alle regole di esclusione.

Le esclusioni Git non sostituiscono i permessi del filesystem e non rimuovono eventuali dati già inseriti nella cronologia dei commit.

## Installazione e configurazione (Installation and Setup)

### Prerequisiti

- Python 3.14, versione utilizzata durante lo sviluppo.
- Windows 11 e PowerShell per riprodurre l'ambiente di sviluppo originale.
- Git per il versionamento e il download del repository.
- Visual Studio Code o un altro editor.
- Un browser per utilizzare l'interfaccia web.

### 1. Configurazione dell'ambiente virtuale

Aprire la cartella principale del progetto, contenente `main.py`, `app.py` e `requirements.txt`.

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
python -c "from database import crea_tabelle; crea_tabelle()"
```

Il comando richiama esplicitamente la funzione di inizializzazione dello schema e dei ruoli predefiniti. Non crea automaticamente gli account o i server di laboratorio.

### 4. Creazione del primo account amministrativo

Questa procedura è necessaria soltanto per una nuova installazione con database appena inizializzato e senza account amministrativi.

Avviare la console interattiva Python dal terminale:

```powershell
python
```

All'interno della console Python (`>>>`), eseguire:

```python
from utenti import aggiungi_utente
from getpass import getpass
aggiungi_utente("Admin", "admin@example.com", getpass("Scegli una password: "), 1)
exit()
```

L'ID 1 identifica il ruolo admin nel database appena inizializzato. L'indirizzo è un esempio di laboratorio da sostituire, se necessario, con il proprio. Scegliere una password personale e non inserirla nel codice sorgente, nel README o nel repository.

### 5. Avvio della versione CLI

```powershell
python main.py
```

Inserire email e password dell'account creato. Il gestionale apre il menu corrispondente al ruolo assegnato.

### 6. Avvio della versione web Flask

```powershell
python app.py
```

Aprire nel browser:

**http://127.0.0.1:5000**

Autenticarsi con l'account creato e utilizzare la dashboard e le pagine disponibili per il proprio ruolo.

Il server Flask utilizzato per lo sviluppo è eseguito in locale, con debug disattivato. Non è un server destinato alla produzione. Per arrestarlo, premere **CTRL + C** nel terminale.

### 7. Popolamento facoltativo dell'inventario

Dopo il primo accesso, utilizzare le funzioni amministrative per creare gli account dei ruoli necessari e aggiungere i quattro server di esempio riportati nella sezione Inventario dei server di laboratorio. Un account sysadmin può gestire l'inventario.

Nomi, credenziali e dati del database locale non sono distribuiti con il codice.

### 8. Esecuzione dei test

```powershell
python -m pytest -v
```

Al termine delle attività è possibile disattivare l'ambiente virtuale:

```powershell
deactivate
```

## Struttura del repository (Repository Structure)

```text
Labnet/
├── main.py
├── menu.py
├── app.py
├── utenti.py
├── ruoli.py
├── server.py
├── database.py
├── audit_log.py
├── requirements.txt
├── .gitignore
├── README.md
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── utenti.html
│   ├── ruoli.html
│   ├── server.html
│   ├── audit_log.html
│   └── errore.html
├── static/
│   └── style.css
└── tests/
    ├── test_utenti.py
    ├── test_ruoli.py
    ├── test_server.py
    ├── test_autorizzazioni.py
    ├── test_audit_log.py
    └── test_app.py
```

Il diagramma mostra i principali file sorgente e di test. Il database `archivio_server.db`, i file `archivio_server.db-*`, l'ambiente virtuale `venv/`, le cache `__pycache__/` e `.pytest_cache/` e i file `.env` sono esclusi dal versionamento mediante `.gitignore`.

## Competenze tecniche applicate (Technical Skills)

| Area professionale | Competenze applicate |
| --- | --- |
| Python Development | Programmazione modulare, funzioni, strutture dati, eccezioni e CLI |
| Web Development | Flask, routing, HTTP GET/POST, sessioni, HTML, CSS, Jinja2, moduli e template |
| System Administration | Gestione delle utenze applicative, ruoli, inventario IT e stati operativi registrati |
| Networking | Indirizzamento IPv4/IPv6, IPAM, validazione e normalizzazione IP, prevenzione delle duplicazioni |
| Database Management | SQLite, SQL, CRUD, schema relazionale, query parametrizzate e integrità referenziale |
| Cybersecurity | Password hashing, autenticazione, sessioni, RBAC, privilegio minimo, CSRF, analisi delle dipendenze e revisione del repository |
| SOC / Asset Management | Consultazione in sola lettura dell'inventario, registro attività, analisi di esiti applicativi e identificazione degli asset |
| Software Quality Assurance | Fixture, database isolati, parametrizzazione, test HTTP, controllo degli effetti sul database e regression testing |
| Development Environment | Git, GitHub, venv, gestione delle dipendenze, PowerShell e Visual Studio Code |

## Limiti attuali e sviluppi futuri (Roadmap)

Labnet è un progetto di laboratorio destinato all'apprendimento e alla documentazione delle competenze tecniche.

Nella versione attuale, l'inventario contiene dati registrati manualmente: lo stato dei server non è rilevato in tempo reale e l'applicativo non esegue connessioni alle macchine gestite. L'IPAM è limitato a un singolo indirizzo per server. L'Audit Log contiene eventi dell'applicazione e non log reali delle infrastrutture. Non sono implementati autenticazione multifattore, limitazione dei tentativi di login o cifratura del database. L'interfaccia Flask è stata collaudata localmente; una distribuzione in produzione richiederebbe ulteriori controlli, configurazione, hardening e verifiche di sicurezza.

Sviluppi futuri, non ancora implementati:

- Integrazione con una macchina virtuale Ubuntu Server per effettuare verifiche reali sull'infrastruttura di laboratorio.
- Monitoraggio della raggiungibilità dei server e verifica delle porte TCP.
- Aggiornamento automatico dello stato operativo in base ai controlli di rete.
- Deployment dell'interfaccia web su una macchina virtuale Ubuntu Server, con configurazione di un server applicativo adatto e HTTPS.
- Integrazione progressiva dei servizi di laboratorio e di strumenti di monitoraggio, incluso Wazuh.
- Estensione dell'IPAM per gestire più indirizzi e interfacce di rete.
- Report delle attività, miglioramenti della gestione dei log ed eventuale esportazione.
- Ulteriore estensione dei controlli di sicurezza, dei test e delle verifiche di autorizzazione.
- Verifica di una nuova installazione in un ambiente pulito e documentazione di deployment.

## Finalità professionale

Labnet è stato sviluppato come progetto pratico di portfolio per consolidare e dimostrare competenze trasversali nell'ambito della sistemistica informatica, del networking, della cybersecurity e dello sviluppo Python, con particolare riferimento ai profili **Junior System & Network Administrator** e **IT Infrastructure Technician**.

La versione attuale documenta il percorso dalla progettazione di un gestionale CLI alla realizzazione di un'applicazione web con autenticazione, controllo degli accessi, inventario, Audit Log e test automatici.
