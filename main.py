# Avvio del gestionale server informatici

from database import crea_tabelle
from menu import login


def main() -> None:
    """Inizializza il database e avvia il gestionale."""
    crea_tabelle()
    login()

if __name__ == "__main__":
    main()
