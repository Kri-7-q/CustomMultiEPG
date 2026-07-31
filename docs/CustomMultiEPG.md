# Projektplan.md

# CustomMultiEPG

> **A modern graphical EPG for Enigma2**

---

# Projektziel

**CustomMultiEPG** ist ein modernes grafisches EPG für Enigma2.

Ziel ist eine deutlich bessere Übersicht und Bedienbarkeit als bei den vorhandenen EPG-Plugins, ohne dabei die bewährte Enigma2-Infrastruktur zu ersetzen.

Das Plugin verwendet vollständig die vorhandenen Enigma2-Datenquellen (Bouquets, EPG, Timer, Senderverwaltung), bietet jedoch eine komplett neu entwickelte Benutzeroberfläche.

---

# Projektphilosophie

## Enigma2 liefert

* Bouquets
* Sender
* EPG-Daten
* Timer
* Picons
* Senderumschaltung

## CustomMultiEPG liefert

* moderne Benutzeroberfläche
* intuitive Bedienung
* schnelle Navigation
* bessere Übersicht
* modularen Programmaufbau

---

# Entwicklungsziele

## Übersichtlichkeit

Der Benutzer soll möglichst viele Sender gleichzeitig sehen können, ohne dass die Darstellung unübersichtlich wird.

---

## Geschwindigkeit

Alle wichtigen Funktionen sollen direkt über die Fernbedienung erreichbar sein.

Möglichst keine verschachtelten Menüs.

---

## Lesbarkeit

Optimiert für Full-HD-Fernseher und Beamer.

* große Schrift
* hoher Kontrast
* deutliche Cursoranzeige
* klare Farben

---

## Erweiterbarkeit

Der Quellcode soll modular aufgebaut werden.

Neue Funktionen sollen ergänzt werden können, ohne bestehende Komponenten zu verändern.

---

# GUI-Konzept

## Header

Anzeige der aktuell ausgewählten Sendung.

Enthält:

* Titel
* Untertitel / Episodentitel
* Sendername
* Beginn / Ende
* Fortschrittsbalken
* Vorschaubild (optional)

Beispiel:

```text
+-------------------------------------------------------------+
| Tatort                                      [Vorschaubild]  |
| Das Ende der Wahrheit                                      |
| 20:15 - 21:45   ████████████░░░░░░   58 %                  |
| Das Erste HD                                               |
+-------------------------------------------------------------+
```

---

## Timeline

Horizontale Zeitachse.

Anzeige:

* Uhrzeiten
* verschiebbarer Zeitbereich
* permanente "Jetzt"-Linie

Taste:

**0**

→ jederzeit zur aktuellen Uhrzeit springen.

---

## Senderliste

Anzeige:

* ausschließlich Picons
* Sender aus dem aktuellen Bouquet
* seitenweises Blättern

---

## Programmübersicht

Jede Sendung wird als eigener Block dargestellt.

Eigenschaften:

* gekürzte Titel mit "..."
* klare Hervorhebung der Auswahl
* hohe Lesbarkeit

---

## Statusleiste

Anzeige der wichtigsten Fernbedienungstasten.

Beispiel:

```text
ROT    Aufnahme

GRÜN   Umschalten

GELB   Jetzt

BLAU   Suche

INFO   Details

EXIT   Schließen
```

---

# Bedienkonzept

## ▲ ▼

Sender wechseln

---

## ◀ ▶

Timeline verschieben

---

## Page+

nächste Senderseite

---

## Page-

vorherige Senderseite

---

## OK

Wenn Sendung bereits läuft:

→ direkt auf den Sender umschalten.

Bei zukünftigen Sendungen:

→ Auswahlmenü öffnen.

---

## INFO

Eigenes Detailfenster öffnen.

---

## EXIT

EPG schließen.

---

## 0

Sofort zurück zur aktuellen Uhrzeit.

---

## ROT

Aufnahmetimer erstellen.

---

# Detailfenster

Eigener Screen.

Anzeige:

* Titel
* Untertitel
* vollständige Beschreibung
* Sender
* Beginn
* Ende

Navigation:

▲ ▼ scrollen

EXIT zurück

---

# Technische Architektur

```text
CustomMultiEPG
│
├── plugin.py
├── CustomMultiEPG.py
├── epgmodel.py
├── renderer.py
├── timeline.py
├── navigation.py
├── infowindow.py
├── timer.py
├── picons.py
├── theme.py
└── skin.xml
```

---

# Aufgaben der Module

## plugin.py

Plugin registrieren und starten.

---

## CustomMultiEPG.py

Hauptfenster.
Die Python Komponenten sind vorkompiliert.
Die Quellen sind in:
/media/build/vti-dorie/build/tmp/work/armv7ahf-vfp-neon-oe-linux-gnueabi/enigma2-python/enigma2-python-vti-15.0.04-20200921-r01r04/git/lib/python/Components/Label.py

---

## epgmodel.py

Kommunikation mit Enigma2.

Lädt:

* Bouquets
* Sender
* Events

---

## renderer.py

Darstellung:

* Timeline
* Sendungsblöcke
* Cursor
* Fortschrittsbalken

---

## timeline.py

Zeitberechnung.

---

## navigation.py

Fernbedienung.

---

## infowindow.py

Detailansicht.

---

## timer.py

Aufnahmetimer.

---

## picons.py

Senderlogos.

---

## theme.py

Verwaltet:

* Farben
* Schriftgrößen
* Abstände
* Icons
* Hervorhebungen

---

# Entwicklungsphasen

## Phase 1

Projektstruktur

* Plugin startet
* Fenster öffnet

☐

---

## Phase 2

Bouquets lesen

☐

---

## Phase 3

Sender anzeigen

☐

---

## Phase 4

EPG-Daten laden

☐

---

## Phase 5

Timeline darstellen

☐

---

## Phase 6

Picons anzeigen

☐

---

## Phase 7

Navigation

☐

---

## Phase 8

Detailfenster

☐

---

## Phase 9

Timer

☐

---

## Phase 10

Optimierung

☐

---

# Version 2

Geplante Erweiterungen:

* Zoomstufen
* verschiedene Themes
* konfigurierbare Schriftgrößen
* Sendungsbilder
* Suchfunktion
* Genre-Farben
* konfigurierbare Farbtasten
* Animationen

---

# Version 3

Mögliche Erweiterungen:

* mehrtägige Timeline
* Favoritenfilter
* Mini-TV
* verschiedene Ansichten
* Plugin-Schnittstellen

---

# Entwicklungsgrundsätze

Neue Funktionen werden nur übernommen, wenn sie mindestens eines der folgenden Ziele verbessern:

* Übersichtlichkeit
* Bedienbarkeit
* Geschwindigkeit
* Lesbarkeit

Komplexität ohne praktischen Nutzen soll vermieden werden.

---

# Projektmotto

> **Ein gutes EPG zeigt nicht nur Informationen – es führt den Benutzer schnell und intuitiv zur gewünschten Sendung.**

# Tutorials

https://de.scribd.com/doc/283077847/Dreambox-Enigma2-Plugin-tutorial
