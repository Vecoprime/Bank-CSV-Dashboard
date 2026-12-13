# Bank CSV Dashboard

Ein persönliches Auswertungs-Tool in Python, entstanden als finales Projekt für **CS50’s Introduction to Programming with Python (CS50P)**. Es liest Kontoauszüge (in Form von CSV-Dateien) ein, kategorisiert Buchungen automatisch, berechnet Kennzahlen, erkennt wiederkehrende Zahlungen (Abonnements) und erstellt Kreisdiagramme für Einnahmen und Ausgaben.

## Voraussetzungen und Format

- **Trennzeichen:** Semikolon (`;`)
- **Pflichtspalten:** `Payee`, `Description`, `Amount`
- **Testdaten:** Zum Ausprobieren liegen die Beispieldateien `october.csv` und `november.csv` im Format `Date;Payee;Description;Amount;Currency` vor.

## Funktionen und Aufbau

- **`project.py`:** Prüft die Datei auf Semikolon-Trennzeichen und Pflichtspalten, wobei bei ungültiger Eingabe der Fehler geschildert und gezielt erneut abgefragt wird. Nach dem Import der Datei stehen Auswertungen wie *Net Balance* (Einnahmen - Ausgaben), *Income*, *Expenses*, Kreisdiagramme, der Import einer zweiten Datei sowie der *Exit* bereit.
- **Monatsvergleich (bei zweiter CSV):** *Show Percentages* zeigt starke Veränderungen oder neue/weggefallene Kategorien im Vergleich zum vorherigen Monat; *Find Subscriptions* sucht nach übereinstimmendem *Payee* und *Amount* in beiden Dateien.
- **Kategorisierung (`categories.py`):** Sammlung von Schlüsselwörtern, auf welche `project.py` zugreift, um die Zahlungen in einer neuen Datei zu kategorisieren.
- **`Statement`-Klasse:** Ist für die Berechnungen von *Net Balance*, *Income* und *Expenses* verantwortlich.
- **`test_project.py`:** Testet die Kernfunktionen (`test_determine_categorize`, `test_categorize` und `test_getcsv`) mit `pytest`.

## Verwendete Bibliotheken und Designentscheidungen

- **`InquirerPy`:** Ermöglicht saubere interaktive Menüs ohne eigene Regex- oder Zahlenvalidierung für Menüpunkte.
- **`matplotlib`:** Erstellt die Kreisdiagramme für Einnahmen und Ausgaben.
- **Bewusste Grenzen:** Statt einer kompletten Händlerdatenbank nutzt `categories.py` bewusst eine begrenzte Anzahl an Schlüsselwörtern, um Zahlungen zu kategorisieren. Eine manuelle Einzelabfrage für jede Buchung, welche außerhalb der Kategorien liegt (und somit als `other` kategorisiert wird), wurde verworfen, da sie bei größeren Dateien für den Nutzer zu zeitaufwendig wäre. Für die Entwicklung wurden synthetische Test-CSV-Dateien statt echter Kontoauszüge verwendet.

## Installation und Start

1. Abhängigkeiten installieren (`matplotlib>=3.10.0` und `InquirerPy` aus `requirements.txt`).
2. `python project.py` starten und eine passende CSV-Datei angeben.
