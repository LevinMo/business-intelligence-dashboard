# Sales Intelligence | Business Intelligence Dashboard

Ein reproduzierbarer BI-Prototyp für ein fiktives Unternehmen: von synthetischen Transaktionen über SQL-Kennzahlen bis zum interaktiven Management-Dashboard. Keine realen Kundendaten.

## Demo
`dashboard.html` im Browser öffnen. Jahr, Region und Kategorie filtern; gefilterte Daten als CSV exportieren. Keine Installation oder Internetverbindung erforderlich.

## Reproduzieren (Python 3.10+)
```bash
python generate_data.py
python build_dashboard.py
python -m unittest discover -s tests -v
```

## Architektur
```mermaid
flowchart LR
 A[Python synthetic sales] --> B[CSV]
 B --> C[SQLite fact_sales view]
 C --> D[HTML dashboard]
 B --> E[Power Query / Power BI]
 E --> F[DAX measures]
```

### Fachliche KPIs
- Umsatz nach Rabatt, Deckungsbeitrag = Umsatz minus variable Kosten (nicht Jahresüberschuss).
- Marge = Deckungsbeitrag / Umsatz; Bestellungen und eindeutige Kunden.
- Produkt- und Regionalperformance; Zeitreihe mit einfacher 3-Monats-Durchschnittsprognose. Keine statistische Validierung; kein produktionsreifes Forecasting.
- Geldbeträge in Cent im Ausgangsdatensatz, Rabatt in Basispunkten. Eine Zeile entspricht einer Bestellung.

## Power BI Desktop (Windows)
1. `data/sales.csv` importieren, Tabelle `Sales` nennen. Alternativ `powerbi/import.pq` als leere Power-Query-Abfrage nutzen und Dateipfad anpassen.
2. Datum als Datumstyp; numerische Felder als Ganzzahl setzen. Kalender per DAX-Tabelle `Calendar = CALENDAR(MIN(Sales[date]), MAX(Sales[date]))` erzeugen, als Datumstabelle markieren und `Calendar[Date]` 1:n mit `Sales[date]` verbinden.
3. Measures aus `powerbi/measures.dax` einzeln anlegen. Umsatz/Kosten als EUR und Marge/Wachstum als Prozent formatieren.
4. Karten (Umsatz, Deckungsbeitrag, Marge, Kunden), Linienchart (Kalenderdatum/Umsatz), Balkenchart (Region/Umsatz), Produkttabelle und Slicer für Jahr/Region/Kategorie anlegen. SQL-Kennzahlen aus `sql/analytics.sql` als Gegenprobe nutzen.

**Hinweis:** Das funktionsfähige Browser-Dashboard ist kein natives Power-BI-Reportfile. M-/DAX-Vorlagen sind beigefügt, wurden aber nicht in Power BI Desktop ausgeführt. Die PBIX-Datei selbst erstellen und Werte abgleichen, bevor Power BI als praktische Qualifikation genannt wird.

## Interview / eigene Erweiterung
Warum ist die Marge nicht der Mittelwert einzelner Margen? Wie vermeidet man doppelte Kundenzählung? Wie prüft man ein Forecast-Modell gegen eine Baseline? Als eigener Beitrag: YoY-Ansicht und Backtesting ergänzen; Power-BI-Bericht erstellen und Screenshots einchecken. Siehe `PORTFOLIO_NOTES.md`.
