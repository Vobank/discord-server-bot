# Bot für einen Gaming-Discord-Server

[English](README.md) | [**Deutsch**](README.de.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Español](README.es.md) | [Polski](README.pl.md) | [Türkçe](README.tr.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md) | [Українська](README.uk.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

Ein russischsprachiger Bot, der den Server selbst aufbaut und für Ordnung sorgt: ein Fragebogen für Neulinge,
Spiele-Abteilungen mit eigenen Administratoren, Musik, persönliche Sprachräume, Level und Erfolge, Geburtstage, ein
Kino, Bewerbungen fürs Team, Spam-Schutz und vieles mehr.

Alles wird im **Kontrollpanel** eingestellt, einem normalen Windows-Programm, ohne Dateien zu bearbeiten und ohne
Programmierkenntnisse. Der Bot kann auf mehreren Computern und auf einem Host laufen: Fällt einer aus, läuft der Bot
von selbst auf einem anderen weiter.

Hinweis: Die Oberfläche des Bots (Kanal- und Rollennamen, Schaltflächen, Nachrichten) ist auf Russisch. Russische
Namen, die du siehst oder eingibst, bleiben unten unverändert, mit einer deutschen Erklärung in Klammern.

<p align="center">
  <img src="docs/manager_overview.de.png" width="88%" alt="Kontrollpanel: Übersicht">
</p>
<p align="center"><sub>Auf diesen Screenshots ist der Text des Kontrollpanels übersetzt; das Panel selbst ist auf Russisch.</sub></p>

<p align="center">
  <img src="docs/welcome.de.png" width="44%" alt="Begrüßungskarte für neue Mitglieder">
  <img src="docs/film.de.png" width="44%" alt="Filmkarte im Kino">
</p>

## Inhalt

1. [Funktionen](#funktionen)
2. [Was du brauchst](#was-du-brauchst)
3. [Installation](#installation)
4. [Kontrollpanel](#kontrollpanel)
5. [Was der Bot auf dem Server erstellt](#was-der-bot-auf-dem-server-erstellt)
6. [Mehrere Computer und Hosting](#mehrere-computer-und-hosting)
7. [Bot-Befehle](#bot-befehle)
8. [Aktualisieren](#aktualisieren)
9. [Fehlerbehebung](#fehlerbehebung)
10. [Dateien und manuelle Einrichtung](#dateien-und-manuelle-einrichtung)
11. [Sicherheit](#sicherheit)
12. [Für Entwickler](#für-entwickler)

---

## Funktionen

| Funktion | Was sie macht |
|---|---|
| **Fragebogen für Neulinge** | Ein Neuling sieht nur die Regeln und den Fragebogen-Kanal. Er wählt Geschlecht, Geburtsdatum und Spiele, danach öffnet sich der Server. Der Fragebogen lässt sich nicht umgehen: Rollen, die andere Bots vergeben, warten, bis er ausgefüllt ist |
| **Spiele-Abteilungen** | Jedes Spiel hat eine eigene Rolle, eine Kanalkategorie (News, Chat, Screenshots, "Создать канал" (Kanal erstellen)) und einen eigenen Abteilungsadministrator. Dieser moderiert nur seine Abteilung |
| **Admin-Panel in Discord** | Rollen vergeben und entziehen, Verwarnungen, Timeouts, Kick und Ban mit einem aus den Regeln gewählten Grund, Ankündigungen, Geburtstage der Mitglieder, Hinweise "wer welche Rolle bekommen sollte" |
| **Moderator-Panel** | Ein eigenes Panel für Moderatoren: nur Strafen, keine gefährlichen Schaltflächen |
| **Begrüßungskarte** | Ein Willkommensbild mit Avatar und Mitgliedsnummer. Eigener Hintergrund und eigene Farben |
| **Musik** | `/play` per Name oder Link (YouTube, VKontakte, SoundCloud), Playlists, Genres, Radio. Der Player ist eine einzige Karte: Cover, Titel, Lautstärke, Spulen, Wiederholen. Sammlungen: eine gemeinsame (alles, was gespielt wurde) und eine persönliche für jedes Mitglied |
| **Persönliche Sprachräume** | Ein Mitglied tritt "Создать канал" (Kanal erstellen) bei und bekommt einen eigenen Raum: Es kann ihn sperren (🔒 erscheint im Namen), umbenennen, ein Limit setzen, jemanden einladen oder rauswerfen. Ein leerer Raum wird automatisch gelöscht |
| **Level und Erfolge** | Level für Nachrichten, Rollen für Aktivität, Erfolge wie "Полуночник" (Nachteule) und "Меломан" (Musikliebhaber), Bestenlisten |
| **Geburtstage** | Glückwünsche im Kalender, eine Geburtstagsrolle für den Tag, Feiertage |
| **Kino** | Vorführungen mit Ankündigung und Erinnerungen, eine Filmkarte mit Cover, Filmsuche nach Titel oder Schauspieler, eine Filmauswahl mit Abstimmung, ein Event in "Мероприятия" (Events). Eine Moderatoren-Fernbedienung im Kinosaal: Ruhemodus, "Hand heben", Wort erteilen |
| **Team-Bewerbungen** | Ein Fragebogen für Moderatoren und Administratoren, Prüfung per Schaltflächen, ein Sprachkanal für das Gespräch |
| **Familie** | Für GTA RP und ähnliche Spiele: Familienbewerbungen, Personalwesen, eine Probezeit, ein Fahrzeugpool und Aufträge: Crew per Timer zusammenrufen, Anteile an Rechnungen und Geld, eine Schattenliste, ein Wochenbericht |
| **Schutz** | Flood, Wiederholungen, Massenerwähnungen, Phishing-Links, Raids, neue Accounts |
| **Ideen und Ruhmeshalle** | Ideen mit Abstimmung, beste Nachrichten nach Reaktionen, ein wöchentlicher Überblick, `/remind`-Erinnerungen |
| **Kanäle nur für Fotos** | In "Screenshots"-Kanälen löscht der Bot Nachrichten ohne Bilder |
| **Mitgliederzähler** | Ein Sprachkanal mit der Anzahl der Mitglieder |
| **18+-Kanäle** | Geschlossene Kanäle für Mädchen und Jungen ab 18, Zugang anhand der Fragebogen-Daten |
| **News-Weiterleitung** | Kopiert Beiträge aus einem Kanal eines anderen Servers in deinen Kanal |
| **Keine Thread-Meldungen** | Entfernt in allen Kanälen die Systemmeldung "hat einen Thread gestartet"; der Thread selbst bleibt |

Jede Funktion lässt sich abschalten. Eine deaktivierte Funktion wird nicht geladen und erstellt keine Kanäle.

---

## Was du brauchst

- Einen Computer mit **Windows 10 oder 11**, der fast immer eingeschaltet ist: Der Bot läuft, solange der Computer
  läuft. Du kannst weitere Computer oder einen Host hinzufügen, dann fällt der Bot nie aus.
- Einen eigenen Discord-Server, auf dem du Besitzer oder Administrator bist.
- 15 Minuten. Python, FFmpeg und alles Übrige installiert das Installationsprogramm.

Kein Windows? Der Bot läuft auch auf einem Linux-Server oder in Docker, siehe [Hosting](#hosting-und-linux).

---

## Installation

### Schritt 1. Den Bot in Discord erstellen

1. Öffne [discord.com/developers/applications](https://discord.com/developers/applications) und melde dich an.
2. Klicke auf **New Application**, gib den Namen des Bots ein und klicke auf **Create**.
3. Öffne links den Bereich **Bot**:
   - klicke auf **Reset Token**, dann auf **Copy**. Das ist der Schlüssel (Token) des Bots, du brauchst ihn in
     Schritt 3. Der Schlüssel gibt vollen Zugriff auf den Bot: Zeige ihn niemandem;
   - aktiviere weiter unten im Block **Privileged Gateway Intents** die Optionen **Server Members Intent** und
     **Message Content Intent** und klicke dann auf **Save Changes**.
4. Optional: Lade unter **General Information** einen Avatar und eine Beschreibung für den Bot hoch.

### Schritt 2. Herunterladen und installieren

1. Klicke oben auf dieser Seite auf **Code**, dann auf **Download ZIP**.
2. Entpacke das Archiv: Rechtsklick → **Alle extrahieren** ("Извлечь всё").
3. Doppelklicke im entpackten Ordner auf **`УСТАНОВИТЬ.bat`** (INSTALLIEREN.bat).
   Wenn Windows "Der Computer wurde durch Windows geschützt" ("Система Windows защитила ваш компьютер") anzeigt,
   klicke auf **Weitere Informationen** ("Подробнее") → **Trotzdem ausführen** ("Выполнить в любом случае").
4. Warte 5-10 Minuten. Das Installationsprogramm installiert Python, FFmpeg, Deno und die Bibliotheken des Bots und
   kopiert den Bot in den Ordner `C:\Users\<name>\DiscordBot`. Am Ende öffnet sich das **Kontrollpanel**, und auf dem
   Desktop erscheint eine Verknüpfung.

> **So öffnest du das Panel später.** Über die Desktop-Verknüpfung oder die Datei **`Запуск.bat`** (Start.bat). Sie
> liegt im Ordner des Bots (`C:\Users\<name>\DiscordBot`) und im heruntergeladenen Ordner. Die heruntergeladene
> `Запуск.bat` findet den installierten Bot selbst.

### Schritt 3. Den Bot verbinden

Das Panel öffnet sich im Bereich **Подключение** (Verbindung).

1. Füge den Schlüssel des Bots aus Schritt 1 ein und klicke auf **Проверить** (Prüfen). Das Panel zeigt den Namen des
   Bots und ob die nötigen Berechtigungen aktiviert sind.
2. Klicke auf **Пригласить** (Einladen), wähle deinen Server und bestätige. Der Bot braucht Administratorrechte, um
   Kanäle und Rollen zu erstellen.
3. Klicke erneut auf **Проверить** (Prüfen) und wähle den Server in der Liste aus.
4. Klicke unten im Fenster auf **Сохранить** (Speichern) (oder Strg+S).

### Schritt 4. Für deinen Server einrichten

Gehe die Bereiche links der Reihe nach durch. Jeder ist unten im Abschnitt [Kontrollpanel](#kontrollpanel)
ausführlich beschrieben.

- **Основное** (Allgemein) - der Name des Bots, der Servername, die Zeitzone.
- **Функции** (Funktionen) - was eingeschaltet wird und wie es konfiguriert wird.
- **Игры и отделы** (Spiele und Abteilungen) - die Spiele für den Fragebogen und ihre Kategorien.
- **Роли** (Rollen), **Каналы** (Kanäle) - Namen. Gibt es auf dem Server bereits eine Rolle oder einen Kanal mit
  diesem Namen, verwendet der Bot den vorhandenen.
- **Правила** (Regeln) - der Text der Serverregeln.
- **Оформление** (Erscheinungsbild) - Hintergrund und Farben der Begrüßungskarte, mit Vorschau.

Änderungen werden erst nach **Сохранить** (Speichern) übernommen. Bis dahin kannst du sie mit der Schaltfläche
**Отменить** (Abbrechen) unten im Fenster verwerfen.

### Schritt 5. Den Server aufbauen

1. Öffne **Обслуживание** (Wartung) → **Что создаст бот** (Was der Bot erstellen wird) → **Проверить** (Prüfen). Es
   erscheint eine Liste der fehlenden Rollen und Kanäle. Es wird nichts verändert.
2. Klicke auf **Построить сервер** (Server aufbauen). Der Bot erstellt, was fehlt, und platziert die Panels mit
   Schaltflächen. Er löscht nichts und fasst vorhandene Kanäle nicht an.
3. Öffne in Discord **Servereinstellungen → Rollen** und ziehe die Rolle des Bots so weit nach oben wie möglich,
   unter die Rolle des Besitzers. Der Bot kann nur Rollen vergeben, die unter seiner eigenen liegen.
4. Klicke noch einmal auf **Построить сервер** (Server aufbauen): Der Bot bringt die Rollen in die richtige
   Reihenfolge.

### Schritt 6. Den Bot starten

Öffne **Обзор** (Übersicht) und klicke auf **Запустить** (Starten). Nach wenigen Sekunden wechselt der Status unter
dem Namen des Bots zu "Работает на этом ПК" (Läuft auf diesem PC). Danach startet der Bot von selbst mit Windows.

Prüfe das Ergebnis: Tritt dem Server mit einem zweiten Account bei und durchlaufe den Fragebogen als Neuling.

---

## Kontrollpanel

Das Panel öffnet sich über die Desktop-Verknüpfung oder die Datei `Запуск.bat`. Die Bereiche stehen links, und unter
dem Namen des Bots steht sein aktueller Zustand.
Das Design folgt Windows (hell oder dunkel); es lässt sich im Bereich "О программе" (Über) ändern.

<p align="center">
  <img src="docs/manager_features.de.png" width="88%" alt="Der Bereich Funktionen">
</p>

### Обзор (Übersicht)

Der Hauptbildschirm: ob und wo der Bot läuft, wie lange ohne Unterbrechung, die Code-Version, wann die Datenbank
zuletzt gesichert wurde. Die Schaltflächen **Запустить** (Starten), **Перезапустить** (Neustarten) und
**Остановить** (Anhalten).

Solange der Bot nicht vollständig eingerichtet ist, wird hier eine Liste "Первые шаги" (Erste Schritte) mit einem
Sprung zum passenden Bereich angezeigt. Bei mehreren Computern siehst du, welche davon online sind und wie stark sie
ausgelastet sind.

### Подключение (Verbindung)

- Der Schlüssel des Bots: Schlüsselprüfung, ein Hinweis, falls Berechtigungen fehlen.
- Serverauswahl und Einladung des Bots.

Der Schlüssel wird nur auf diesem Computer gespeichert (die Datei `.env`).

### Основное (Allgemein)

- Der Name des Bots: wird im Panel, in Verknüpfungen und in Installationsprogrammen angezeigt.
- Der Servername: wird in Begrüßungen, Regeln und auf Bildern verwendet.
- Der Nickname des Bots auf dem Server.
- Die Zeitzone und ihre Bezeichnung, zum Beispiel "20:30 (МСК)" (Moskauer Zeit).

### Функции (Funktionen)

Jede Funktion des Bots ist ein eigener Block mit einem Schalter. Klappe den Block auf, um die Details einzustellen:

- **Levels** - wie viele Nachrichten pro Level nötig sind;
- **Geburtstage** - zu welcher Uhrzeit die Glückwünsche gesendet werden;
- **Team-Bewerbungen** - nach wie vielen Tagen man sich erneut bewerben kann;
- **Schutz** - Flood-Schwellen, Timeouts, Raid-Schutz;
- **Musik** - der VKontakte-Schlüssel für Playlists;
- **News-Weiterleitung** - die Liste der Quellkanäle.

### Игры и отделы (Spiele und Abteilungen)

Die Liste der Spiele für den Fragebogen: das Emoji auf der Schaltfläche, der Name, die Rolle, die zusätzlichen Rollen
der Abteilung. Für jedes Spiel erstellt der Bot eine Kategorie mit Kanälen und eine Rolle für den
Abteilungsadministrator. Hat ein Spiel bereits eine eigene Kategorie, gib ihre ID ein: Der Bot baut sie nicht um, er
ergänzt nur die Rechte des Abteilungsadministrators.

### Роли (Rollen)

- Namen der Rollen für Administration und Mitglieder, Geschlechtsrollen.
- Rollen für Nachrichten, Erfolge mit Bedingungen.
- Benannte Rollen mit Inhabern.
- Hinweise "wer sie bekommen soll" für das Admin-Panel.
- Rollen anderer Bots, die unter allen anderen bleiben müssen.

### Каналы (Kanäle)

Namen aller Kategorien und Kanäle, nach Funktionen gruppiert. Bei wichtigen Kanälen kannst du eine ID eingeben:
Dann lässt sich der Kanal in Discord umbenennen, und der Bot findet ihn trotzdem.

### Правила (Regeln)

Der Text der Regeln: eine Einleitung, Abschnitte mit Punkten, Strafen, eine Unterschrift. Platzhalter:

| Platzhalter | Was eingesetzt wird |
|---|---|
| `{server}` | der Servername |
| `{games}` | die Liste der Spiele |
| `{welcome}` | ein Link zum Fragebogen-Kanal |
| `{girls}`, `{boys}` | die 18+-Kanäle |

Die Schaltfläche **Опубликовать в Discord** (In Discord veröffentlichen) postet die Regeln erneut im Regeln-Kanal.

### Оформление (Erscheinungsbild)

Hintergrund, Farben und Beschriftungen der Begrüßungskarte mit Live-Vorschau. Dieselben Farben werden auch in den
Filmkarten verwendet.

### Компьютеры (Computer)

Der Modus mit mehreren Computern und das Hosting. Mehr dazu im [eigenen Abschnitt](#mehrere-computer-und-hosting).

### Обслуживание (Wartung)

- Server prüfen und aufbauen, Regeln veröffentlichen.
- Updates: die Code-Version, Verteilung an andere Computer, Prüfung.
- Datenbank-Backups.
- Autostart mit Windows, eine Desktop-Verknüpfung, schneller Zugriff auf Dateien.

### Журнал (Protokoll)

Protokolle des Bots, des Dispatchers und des Panels selbst. Suche, ein Filter "Только ошибки" (Nur Fehler),
Aktualisierung in Echtzeit.

### Nach dem Speichern

Der Bot übernimmt die neuen Einstellungen nach einem Neustart. Nach **Сохранить** (Speichern) bietet das Panel
**Перезапустить сейчас** (Jetzt neu starten) an. Bei mehreren Computern werden die Einstellungen sofort auch an die
anderen gesendet.

---

## Was der Bot auf dem Server erstellt

Die Namen lassen sich im Bereich **Каналы** (Kanäle) ändern. Existiert bereits ein Kanal mit diesem Namen, verwendet
der Bot ihn. Die Kanalnamen sind auf Russisch; die Tabelle gibt Übersetzungen an.

| Kategorie | Kanäle |
|---|---|
| **Information** | Regeln, Start (der Fragebogen), Neulinge, News |
| **Chat** | allgemeiner Chat, Memes; 18+-Kanäle, falls aktiviert |
| **Aktivität** | Kalender, Level, Erfolge, Ideen, Bestes |
| **Sprache** | Raumsteuerung, "Создать канал" (Kanal erstellen), Mitgliederzähler |
| **Spiel** (eine pro Spiel) | News, Chat, Screenshots, "Создать канал" (Kanal erstellen) |
| **Kino** | Plakat, Auswahl, Kinosaal |
| **Team-Bewerbungen** | Bewerben, Bewerbungen, Warten auf das Gespräch |
| **Familie** | falls aktiviert |
| **Admin** | Admin-Panel, Mini-Panel, Moderator-Panel, Chats, Protokolle, Bewertungen, Kino-Einstellungen |

Rollen: Mitglied, Neuling ohne Fragebogen, Chef-Admin, Chef-Moderator, Administration, Moderator, Geschlechtsrollen,
Spielrollen und Abteilungsadministratoren, Level, Erfolge, Geburtstagskind, Filmfan.

Berechtigungen:

- ein Neuling ohne Fragebogen sieht nur die Regeln, den Fragebogen-Kanal und die Begrüßungen;
- die Kategorie eines Spiels sehen nur diejenigen, die dieses Spiel gewählt haben;
- ein Abteilungsadministrator moderiert nur seine eigene Abteilung;
- den Admin-Bereich sehen nur die Administration und der Chef-Moderator; Moderatoren sehen ihr eigenes
  Moderator-Panel und den Moderator-Chat.

---

## Mehrere Computer und Hosting

Der Bot lässt sich auf mehreren Computern installieren (deinen, denen deiner Freunde - bis zu fünf und mehr) sowie
auf einem Host. Zu jedem Zeitpunkt läuft genau **eine Kopie**:

- fällt der Computer aus, auf dem der Bot läuft, übernimmt nach etwa einer Minute ein anderer;
- **der freieste Computer** (standardmäßig an): Jeder Computer meldet seine Auslastung. Fängt jemand auf dem Computer
  mit dem Bot an zu spielen und ist er stark ausgelastet, während ein anderer deutlich freier ist, zieht der Bot
  dorthin um. Der Umzug erfolgt höchstens einmal in 10 Minuten und nie während der Musik;
- ohne diesen Modus arbeitet der Bot strikt nach **Warteschlangennummer**: Nr. 1 übernimmt den Bot immer, Nr. 2
  springt für ihn ein;
- der Modus **"Только по кнопке"** (Nur per Schaltfläche): Ein solcher Computer übernimmt den Bot nie von selbst. Der
  Bot zieht nur dorthin um, wenn du auf **Забрать бота сюда** (Bot hierher holen) klickst;
- die Datenbank (Level, Geburtstage, Filme), die Einstellungen und die Updates ziehen zusammen mit dem Bot um.

All das läuft über den privaten Service-Kanal `bot-sync` auf deinem Server, ohne Dienste von Drittanbietern.

<p align="center">
  <img src="docs/manager_computers.de.png" width="88%" alt="Der Bereich Computer">
</p>

**So aktivierst du es**

1. Der Bereich **Компьютеры** (Computer) → **Включить синхронизацию** (Synchronisierung aktivieren), dann dem
   Neustart des Bots zustimmen.
2. Gib im Block "Установщик для другого компьютера" (Installationsprogramm für einen anderen Computer) Namen, Typ,
   Warteschlangennummer und Modus ein und klicke auf **Собрать на рабочий стол** (Auf dem Desktop erstellen).
3. Übergib das Archiv dem anderen Computer persönlich (USB-Stick, private Nachricht): Es enthält den Schlüssel des
   Bots.
4. Entpacke dort das Archiv und starte `УСТАНОВИТЬ.bat`. Mehr ist nicht nötig.

**Du kannst von jedem Computer aus verwalten.** Der Bereich "Компьютеры" (Computer) zeigt alle Computer: wo der Bot
läuft, wer in Bereitschaft ist, wer offline ist und wie stark jeder ausgelastet ist. Die Schaltflächen wirken dort,
wo der Bot gerade läuft:

| Schaltfläche | Was sie macht |
|---|---|
| Перезапустить бота (Bot neu starten) | startet den Bot dort neu, wo er gerade läuft |
| Забрать бота на этот компьютер (Bot auf diesen Computer holen) | verschiebt den Bot hierher und fixiert ihn: Warteschlange und Auslastung gelten nicht |
| Вернуть по приоритету (Nach Priorität zurückgeben) | hebt die Fixierung auf |
| Опубликовать обновление (Update veröffentlichen; Bereich "Обслуживание" (Wartung)) | sendet Code und Einstellungen an alle Computer |

In Discord zeigt der Befehl `/status` dasselbe an.

### Hosting und Linux

Der Bot läuft auch ohne Windows: auf einem VPS, in Docker oder auf einem Host mit Bot-Panel. Der Host kann einer der
Computer in der Warteschlange sein (zum Beispiel ein ständig laufender Nr. 1) oder der einzige Ort, an dem der Bot
läuft.

Wähle im Bereich **Компьютеры** (Computer) den Typ "Хостинг или сервер" (Host oder Server) und erstelle das Archiv.
Darin liegt `ПРОЧТИ-ХОСТИНГ.txt` (LIES-HOSTING.txt):

| Variante | So startest du es |
|---|---|
| **VPS** (Ubuntu, Debian) | entpacken und `bash install/install.sh` ausführen: Das Skript installiert alles und aktiviert den Autostart (der Dienst `discord-bot`) |
| **Docker** | `docker compose up -d --build` |
| **Host mit Panel** (Pterodactyl und ähnliche) | Dateien hochladen, die Startdatei ist `supervisor.py`, die Abhängigkeiten stehen in `requirements.txt` |

Ist die Synchronisierung nicht aktiviert, läuft der Bot nur auf dem Host. Auf deinem eigenen Computer muss er dann
angehalten werden, sonst starten zwei Bots.

Es geht auch ohne das Archiv: Kopiere `.env.example` nach `.env` und trage den Schlüssel des Bots und die Server-ID
ein. Der Name und die Warteschlangennummer werden mit den Umgebungsvariablen `HOST_NAME` und `HOST_PRIORITY`
festgelegt.

---

## Bot-Befehle

Die meisten Funktionen laufen über Schaltflächen in Kanälen: der Fragebogen, das Admin-Panel, Räume, das Kino.

| Für alle | |
|---|---|
| `/play` `/genre` `/radio` `/skip` `/pause` `/queue` `/volume` `/stop` | Musik |
| `/picks` (`mine: True` für die eigenen) | Song-Sammlungen: die gemeinsame und deine |
| `/contracts-report` | Familienaufträge für eine Woche: Rechnungen, Geld, Kasse |
| `/cinema-remote` | Fernbedienung des Kinosaals (Ruhemodus und Wort erteilen sind für Moderatoren) |
| `/room ...` | dein eigener Sprachraum: Name, Limit, Sperre, Einladung, Kick |
| `/rank` `/top` `/achievements` | Level, Top, Erfolge |
| `/birthday set` `/birthday list` `/birthday privacy` | Geburtstage |
| `/remind` | eine Erinnerung: `30м`, `2ч`, `1д` oder `18:30` (Minuten, Stunden, Tage) |

| Für die Administration | |
|---|---|
| `/setup` | Server aufbauen oder den Aufbau abschließen (dasselbe wie im Panel) |
| `/setup-check` | zeigt, was `/setup` erstellen wird, ohne etwas zu verändern |
| `/rules` | Regeln erneut posten |
| `/panels` | das Fragebogen-Panel erneut posten |
| `/dept-admin add` / `remove` | einen Abteilungsadministrator ernennen oder entfernen |
| `/birthday add` / `remove` | ein Geburtstag für ein Mitglied |
| `/digest` | die Wochenzusammenfassung sofort |
| `/status` | wo der Bot läuft, alle Computer |
| `/welcome-test` | die Begrüßungskarte an dir selbst |

---

## Aktualisieren

Lade das neue ZIP von dieser Seite herunter und kopiere die Dateien in den Ordner des Bots, wobei du vorhandene
ersetzt. **Nicht ersetzen**:

- `.env`, `settings.json`, `rules.json`, `host.json`;
- `bot.db`;
- der Ordner `runtime`.

Dann im Panel: **Обзор → Перезапустить** (Übersicht → Neustarten).

Bei mehreren Computern aktualisierst du einen und klickst auf **Обслуживание → Опубликовать обновление** (Wartung →
Update veröffentlichen): Die anderen aktualisieren sich innerhalb einer Minute selbst.

---

## Fehlerbehebung

| Problem | Was zu tun ist |
|---|---|
| Der Bot ist offline | **Обзор → Запустить** (Übersicht → Starten). Details stehen im Bereich **Журнал** (Protokoll) |
| "Ключ не подходит" (Der Schlüssel passt nicht) | Im Portal: Bot → **Reset Token**, den neuen Schlüssel unter **Подключение** (Verbindung) einfügen |
| Der Bot sieht keine Mitglieder oder den Nachrichtentext nicht | Server Members Intent und Message Content Intent sind nicht aktiviert (Schritt 1). **Подключение** (Verbindung) zeigt, welcher von beiden aus ist |
| Der Bot vergibt keine Rollen | Die Rolle des Bots muss über den Rollen liegen, die er vergibt: Servereinstellungen → Rollen |
| Keine Slash-Befehle | Warte nach dem ersten Start eine Minute und starte Discord neu (Strg+R) |
| YouTube: "Sign in to confirm you're not a bot" | YouTube blockiert den Server des Bots (meist bei Hosting). Der Bot sucht den Song dann selbst bei VK und SoundCloud. So bekommst du YouTube zurück: Melde dich im Browser bei YouTube an, exportiere die Cookies mit einer Erweiterung wie "Get cookies.txt LOCALLY" nach `cookies.txt`, lege die Datei neben den Bot und trage ihren Pfad unter **Функции → Музыка → Cookies YouTube** ein (`YT_COOKIES` in `.env`) |
| VK-Musik wird nicht abgespielt | Dafür ist ein VKontakte-Schlüssel nötig (**Функции → Музыка**). "Token is invalid" bedeutet, dass du einen neuen Schlüssel brauchst |
| Ein Mitglied ist wieder beigetreten und der Fragebogen sagt "bereits ausgefüllt" | Der Bot merkt sich jetzt die Rollen von Mitgliedern, die den Server verlassen, und gibt sie bei der Rückkehr zurück. Admin- oder Moderatorrollen gibt er nicht zurück: Die vergibt die Administration |
| Musik wird nicht abgespielt | Das Installationsprogramm installiert FFmpeg selbst. Falls das fehlgeschlagen ist: `winget install Gyan.FFmpeg` und neu starten. Der Pfad zu FFmpeg lässt sich unter **Функции → Музыка** (Funktionen → Musik) festlegen |
| Bilder werden nicht gezeichnet, nachdem ohne Internet aktiviert wurde | Windows (Smart App Control) blockiert die Bildbibliothek ohne Netzwerk manchmal. Starte den Bot neu, wenn das Internet wieder da ist |
| Fehler des Bots | Der Bot schreibt sie in den Log-Kanal im Admin-Bereich und in das **Журнал** (Protokoll) |

---

## Dateien und manuelle Einrichtung

Alles Folgende wird im Panel geändert. Die Dateien sind nützlich für ein Backup oder den Umzug auf einen anderen
Computer.

| Datei | Was darin steht |
|---|---|
| `Запуск.bat` | öffnet das Kontrollpanel |
| `УСТАНОВИТЬ.bat` | Installation oder Neuinstallation auf diesem Computer |
| `settings.json` | deine Einstellungen: nur das, was von `settings.example.json` abweicht |
| `settings.example.json` | alle Einstellungen mit Standardwerten, nicht ändern |
| `rules.json` | die Serverregeln, falls du sie geändert hast (sonst wird `rules.example.json` verwendet) |
| `.env` | der Schlüssel des Bots, die Server-ID und Daten des Synchronisierungsdienstes - **niemandem zeigen** |
| `host.json` | Name, Warteschlangennummer und Modus dieses Computers |
| `assets/welcome_bg.png` | dein Hintergrund der Begrüßungskarte |
| `bot.db` | die Datenbank: Level, Geburtstage, Filme; Kopien liegen in `runtime/backups` |

---

## Sicherheit

- Der Schlüssel des Bots (`.env`) und die Datenbank (`bot.db`) werden nur auf deinen Computern gespeichert und
  gelangen nie in git (siehe `.gitignore`).
- Falls der Schlüssel möglicherweise bekannt geworden ist, klicke im Portal auf **Reset Token** und füge den neuen
  Schlüssel im Panel ein.
- Der Bot löscht nichts auf dem Server:
  - in vorhandenen Kanälen **ergänzt** er nur die Berechtigungen seiner eigenen Rollen (Neuling ohne Fragebogen,
    Abteilungsadministrator) und fasst andere Berechtigungen nicht an;
  - vollständig konfiguriert er nur seine eigenen Service-Kategorien: den Admin-Bereich und die von ihm erstellten
    Spielkategorien.

---

## Für Entwickler

- Der Bot ist in Python mit discord.py geschrieben. Der Einstiegspunkt ist `bot.py`, die Funktionen liegen in
  `cogs/`.
- Der Dispatcher für mehrere Computer sind `supervisor.py` und `sync.py`.
- Das Kontrollpanel ist das Paket `manager/` (Tkinter und das Theme sv-ttk). Aufbau und Designregeln des Panels sind
  in [`manager/DEVELOPING.md`](manager/DEVELOPING.md) beschrieben.
- Einen Bereich des Panels prüfen, ohne einen echten Bot zu starten:
  `python -m manager.devtools check <section>`.
- Prüfen, dass jede Einstellung im Panel bearbeitbar ist: `python -m manager.coverage`.
- Tests: `python -m pytest tests` (Aufträge, Player, Räume, Kino-Fernbedienung; Discord wird nicht benötigt).
- Player-Icons: `python tools/make_icons.py` zeichnet `assets/icons/*.png`; der Bot lädt sie als Anwendungs-Emojis
  hoch.

## Lizenz

Der Code steht unter der [MIT](LICENSE)-Lizenz. Die Schrift Inter steht unter der
[SIL Open Font License 1.1](assets/fonts/Inter-OFL.txt).
Die Icons sind Segoe Fluent Icons von Windows.
