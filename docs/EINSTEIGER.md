# qbdisplay installieren – Anleitung für Einsteiger

Diese Anleitung ist für alle, die mit PCs wenig Erfahrung haben. Du tippst ein paar Befehle
ab, die hier stehen – Programmierkenntnisse brauchst du nicht. Dauer: etwa 20 Minuten.

**Inhalt**

1. [Worum es geht](#worum-es-geht)
2. [Was du brauchst](#was-du-brauchst)
3. [Installation Schritt für Schritt](#installation-schritt-für-schritt)
4. [Nach der Installation](#nach-der-installation)
5. [Neue Versionen installieren](#neue-versionen-installieren)
6. [Zurück zur QIDI-Oberfläche](#zurück-zur-qidi-oberfläche)
7. [Wenn etwas nicht klappt](#wenn-etwas-nicht-klappt)

## Worum es geht

qbdisplay ist eine neue Oberfläche für den eingebauten Bildschirm des **QIDI Plus4**.

- **Was sich ändert:** nur das Bild auf dem Drucker-Display und die Bedienung dort.
- **Was bleibt:** Die Druckersoftware von QIDI bleibt unverändert: Klipper, Box-Steuerung,
  Fluidd im Browser und QIDI Studio im Heimnetz.
- **Was wegfällt:** die QIDI-Cloud und die QIDI-App.
- **Rückweg:** Die originale QIDI-Oberfläche wird vorher gesichert. Du kommst jederzeit zurück
  (siehe [Zurück zur QIDI-Oberfläche](#zurück-zur-qidi-oberfläche)).

Wichtig: Inoffizielles Projekt, nicht von QIDI. Nutzung auf eigene Gefahr. Bisher nur auf dem
Plus4 mit QIDI-Firmware 2.1.1 getestet.

## Was du brauchst

- [ ] Einen **QIDI Plus4**, eingeschaltet, **ohne laufenden Druck**. Die QIDI Box ist optional.
- [ ] Einen **Windows-PC** (Windows 10 oder 11) im **selben Heimnetz** wie der Drucker
      (gleicher Router, WLAN oder Kabel).
- [ ] Die **IP-Adresse des Druckers** (siehe unten).
- [ ] Das **Passwort des Druckers** für den Benutzer `mks`. Wenn du es nie geändert hast, ist es
      das Standardpasswort von QIDI.
- [ ] Etwa **20 Minuten** Zeit. Der Drucker darf in dieser Zeit nicht ausgeschaltet werden.

Zusätzliche Programme musst du nicht installieren, Windows bringt alles mit.

### Die IP-Adresse des Druckers finden

Die IP-Adresse ist die „Hausnummer“ des Druckers im Heimnetz, zum Beispiel `192.168.178.45`.
Einer dieser Wege reicht:

1. **Am Drucker-Display** (QIDI-Oberfläche): Einstellungen → Netzwerk.
2. **In QIDI Studio:** Reiter „Gerät“.
3. **Im Router** (z. B. FRITZ!Box: Heimnetz → Netzwerk): ein Gerät namens „mkspi“.

Schreib dir die Adresse auf. In dieser Anleitung steht stattdessen immer **DRUCKER-IP**. Dort
setzt du deine Adresse ein.

Tipp: Gib die Adresse im Browser ein, z. B. `http://192.168.178.45`. Erscheint die Fluidd-Seite
des Druckers, ist die Adresse richtig.

## Installation Schritt für Schritt

Vorweg drei Tipps für das schwarze Befehlsfenster („Terminal“):

- **Befehle kopieren statt abtippen:** Befehl hier markieren, mit Strg+C kopieren. Dann im
  Terminal mit der **rechten Maustaste** einfügen und mit **Enter** abschicken.
- **Passwörter sind unsichtbar:** Beim Eintippen des Passworts erscheinen keine Zeichen, auch
  keine Sternchen. Das ist normal. Einfach tippen und Enter drücken.
- **DRUCKER-IP ersetzen:** Überall, wo DRUCKER-IP steht, deine Adresse einsetzen, z. B.
  `mks@192.168.178.45`.

### Schritt 1: Paket herunterladen

1. Öffne [die neueste Version auf GitHub](https://github.com/CharlyBrownFR/qbdisplay-plus4/releases/latest).
2. Scrolle zu **Assets** und klicke auf die Datei **qbdisplay-plus4-…tar.gz**
   (z. B. `qbdisplay-plus4-0.6.3.tar.gz`).
3. Die Datei landet in deinem Ordner **Downloads**. **Nicht entpacken**, sie bleibt so, wie sie ist.

Liegt dort von früher schon eine ältere qbdisplay-Datei, lösche sie vorher. Es soll nur eine im
Ordner liegen.

### Schritt 2: Terminal im Download-Ordner öffnen

1. Öffne den Explorer (gelber Ordner in der Taskleiste) und gehe zu **Downloads**.
2. **Windows 11:** Rechtsklick auf eine freie weiße Fläche im Ordner → **„Im Terminal öffnen“**.
3. **Windows 10:** Umschalttaste gedrückt halten, Rechtsklick auf eine freie Fläche →
   **„PowerShell-Fenster hier öffnen“**.

Es öffnet sich ein dunkles Fenster mit einer Zeile wie `PS C:\Users\Name\Downloads>`.

### Schritt 3: Paket auf den Drucker kopieren

Tippe diesen Befehl ein. Nimm dabei die Versionsnummer deiner Datei und setze deine IP ein:

```
scp qbdisplay-plus4-0.6.3.tar.gz mks@DRUCKER-IP:~
```

Tipp: Tippe nur `scp qbd` und drücke die **Tab-Taste** (↹ links neben Q). Windows ergänzt den
Dateinamen dann selbst.

1. Beim ersten Mal fragt Windows:
   `Are you sure you want to continue connecting (yes/no/[fingerprint])?`
   Tippe **yes** und drücke Enter.
2. Dann kommt `mks@…'s password:`. Tippe das Drucker-Passwort (unsichtbar) und drücke Enter.
3. Eine Zeile mit **100%** zeigt: Die Datei ist auf dem Drucker.

### Schritt 4: Am Drucker anmelden

```
ssh mks@DRUCKER-IP
```

Passwort eingeben und Enter drücken. Die Zeile im Fenster ändert sich zu `mks@mkspi:~$`. Ab
jetzt gehen deine Befehle direkt an den Drucker.

### Schritt 5: Entpacken und installieren

Kopiere diese vier Zeilen einzeln und schicke jede mit Enter ab:

```
tar -xzf qbdisplay-plus4-*.tar.gz
mv qbdisplay-plus4-*/ qbdisplay
cd qbdisplay
./install.sh
```

Was dabei passiert:

1. Die Installation fragt nach `[sudo] password for mks:`. Gib noch einmal dasselbe Passwort ein.
2. Zuerst wird QIDIs Display-Oberfläche gesichert.
3. Dann wird die neue Oberfläche auf das Display gespielt. **Das Display bleibt dabei etwa
   2 bis 5 Minuten dunkel.** Nicht ausschalten, einfach warten.
4. Am Ende steht im Fenster **== Fertig** und „qbdisplay läuft und startet ab jetzt automatisch.“

Erscheint stattdessen das Wort **FEHLER**, sieh unter
[Wenn etwas nicht klappt](#wenn-etwas-nicht-klappt) nach.

### Schritt 6: Abmelden

```
exit
```

Danach kannst du das Fenster schließen. Den PC brauchst du für qbdisplay ab jetzt nicht mehr.

## Nach der Installation

Das Display zeigt kurz das qbdisplay-Startbild und dann die Startseite. Das passiert ab jetzt
bei jedem Einschalten von selbst.

![Startseite von qbdisplay](../preview/01_start_leerlauf.png)

So prüfst du, ob alles läuft:

1. **Temperaturen:** Die Werte für Düse und Bett ändern sich leicht. Dann spricht das Display
   mit dem Drucker.
2. **Box:** Ist eine QIDI Box angeschlossen, siehst du die Slots mit Farben. Ohne Box steht dort
   die externe Spule.
3. **Sprache:** Unter **System → Anzeige** stellst du Deutsch oder Englisch ein.
4. **Version:** Unter **System → Info & Update** steht die installierte qbdisplay-Version.

Drucken geht wie gewohnt: aus QIDI Studio senden oder am Display unter **Dateien** starten.

## Neue Versionen installieren

Updates machst du direkt am Display, ohne PC:

1. **System → Info & Update** öffnen.
2. Auf **Suchen** tippen. Gibt es eine neue Version, wird der Knopf zu **Installieren**.
3. **Installieren** antippen und bestätigen. Das Display lädt das Paket aus dem Internet und
   startet neu.

![System → Info & Update](../preview/18_system_info.png)

Startet die neue Version nicht, geht das Display automatisch zur alten zurück. Der Drucker
braucht dafür Internet, und es darf kein Druck laufen.

## Zurück zur QIDI-Oberfläche

**Am Display, ohne PC (empfohlen):**

1. **System → Info & Update** öffnen.
2. Auf **Zu QIDI** tippen und bestätigen.
3. Etwa **7 Minuten** warten. Das Display ist dabei dunkel. Danach erscheint die gewohnte
   QIDI-Oberfläche.

**Alternativ am PC:** Terminal öffnen wie in Schritt 2, mit `ssh mks@DRUCKER-IP` anmelden wie in
Schritt 4, dann:

```
cd ~/qbdisplay
./uninstall.sh
```

### Firmware-Updates von QIDI

QIDI-Updates funktionieren nur über die QIDI-Oberfläche:

1. Mit **Zu QIDI** zurückwechseln (siehe oben).
2. Das QIDI-Update wie gewohnt einspielen.
3. qbdisplay wieder einschalten: Terminal öffnen, mit `ssh mks@DRUCKER-IP` anmelden, dann:

```
cd ~/qbdisplay
./install.sh
```

## Wenn etwas nicht klappt

Suche die Meldung aus deinem Fenster in der linken Spalte.

| Meldung im Fenster | Was es bedeutet | Was du tust |
| --- | --- | --- |
| `scp` oder `ssh` „wird nicht erkannt“ | Älteres Windows 10 ohne SSH | Windows-Einstellungen → Apps → Optionale Features → „OpenSSH-Client“ hinzufügen, Terminal neu öffnen. |
| `Connection timed out` oder `Could not resolve hostname` | Der PC findet den Drucker nicht | IP prüfen (Browser-Test oben). PC und Drucker müssen im selben Netz sein. |
| `Permission denied` | Passwort falsch | In Ruhe neu eintippen. Groß-/Kleinschreibung beachten, die Eingabe bleibt unsichtbar. |
| `No such file or directory` beim Kopieren | Dateiname falsch oder Fenster nicht im Download-Ordner | Mit der Tab-Taste ergänzen lassen, sonst Schritt 2 wiederholen. |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | Der Drucker hat sich geändert, z. B. nach einem Firmware-Update | Am PC `ssh-keygen -R DRUCKER-IP` eingeben, erneut verbinden und mit **yes** bestätigen. |
| `mv: cannot move … Directory not empty` | qbdisplay war schon einmal installiert | Erst `mv qbdisplay qbdisplay-alt` eingeben, dann ab der zweiten Zeile von Schritt 5 weitermachen. |
| `FEHLER: Es läuft gerade ein Druck` | Während eines Drucks wird nie installiert | Druck abwarten, dann `./install.sh` erneut eingeben. |
| `WARNUNG: keine QIDI-Display-Datei …` und `Trotzdem fortfahren?` | Die Sicherung der QIDI-Oberfläche fehlt | **N** eingeben (Abbruch). Ohne Sicherung gibt es keinen einfachen Rückweg. Hilfe holen (unten). |
| Display bleibt länger als 15 Minuten dunkel | Das Aufspielen hängt | Drucker aus- und einschalten, anmelden, `cd ~/qbdisplay` und `./install.sh` erneut ausführen. |

### Hilfe holen

Lege auf GitHub eine Meldung an:
[Issues → New issue](https://github.com/CharlyBrownFR/qbdisplay-plus4/issues).

Darin sollte stehen:

- Druckermodell und QIDI-Firmware-Version
- Bei welchem Schritt es nicht weiterging
- Der Text aus dem Fenster: mit der Maus markieren, mit Strg+C kopieren und einfügen.
  Passwörter erscheinen dort nie, du kannst den Text gefahrlos teilen.
