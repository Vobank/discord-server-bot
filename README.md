# Bot for a gaming Discord server

[**English**](README.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Español](README.es.md) | [Polski](README.pl.md) | [Türkçe](README.tr.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md) | [Українська](README.uk.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

A Russian-language bot that builds the server by itself and keeps order in it: a questionnaire for newcomers, game
departments with their own administrators, music, personal voice rooms, levels and achievements, birthdays, a movie
theater, staff applications, spam protection and much more.

Everything is configured in the **control panel**, a regular Windows program, without editing files and without
programming. The bot can run on several computers and on a host: if one goes off, the bot continues on another by
itself.

Note: the bot's own interface (channel and role names, buttons, messages) is in Russian. Russian names that you see or
type are kept as they are below, with an English gloss in parentheses.

<p align="center">
  <img src="docs/manager_overview.en.png" width="88%" alt="Control panel: overview">
</p>
<p align="center"><sub>The panel's text is translated on these screenshots; the panel itself is in Russian.</sub></p>

<p align="center">
  <img src="docs/welcome.png" width="44%" alt="New member card">
  <img src="docs/film.png" width="44%" alt="Movie card in the movie theater">
</p>

## Contents

1. [Features](#features)
2. [What you need](#what-you-need)
3. [Installation](#installation)
4. [Control panel](#control-panel)
5. [What the bot creates on the server](#what-the-bot-creates-on-the-server)
6. [Several computers and hosting](#several-computers-and-hosting)
7. [Bot commands](#bot-commands)
8. [Updating](#updating)
9. [Troubleshooting](#troubleshooting)
10. [Files and manual setup](#files-and-manual-setup)
11. [Security](#security)
12. [For developers](#for-developers)

---

## Features

| Feature | What it does |
|---|---|
| **Newcomer questionnaire** | A newcomer sees only the rules and the questionnaire channel. They choose gender, date of birth and games, and then the server opens up. The questionnaire cannot be bypassed: roles given by other bots wait until it is completed |
| **Game departments** | Each game has its own role, a channel category (news, chat, screenshots, "Создать канал" (Create channel)) and its own department administrator. They moderate only their own department |
| **Admin panel in Discord** | Giving and removing roles, warnings, timeouts, kick and ban with a reason chosen from the rules, announcements, members' birthdays, hints on "who should get which role" |
| **Moderator panel** | A separate panel for moderators: punishments only, no dangerous buttons |
| **New member card** | A welcome picture with the avatar and the member number. Your own background and colors |
| **Music** | `/play` by name or link (YouTube, VKontakte, SoundCloud), playlists, genres, radio. The player is one card: cover, title, volume, seeking, repeat. Collections: a shared one (everything that was played) and a personal one for each member |
| **Personal voice rooms** | A member joins "Создать канал" (Create channel) and gets their own room: they can lock it (🔒 appears in its name), rename it, set a limit, invite or kick a person. An empty room is deleted automatically |
| **Levels and achievements** | Levels for messages, roles for activity, achievements such as "Полуночник" (Night Owl) and "Меломан" (Music Lover), leaderboards |
| **Birthdays** | Congratulations in the calendar, a birthday role for the day, holidays |
| **Movie theater** | Screenings with an announcement and reminders, a movie card with a cover, finding a movie by title or by actor, a movie selection with voting, an event in "Мероприятия" (Events). A host remote in the cinema hall: quiet mode, "raise hand", give the floor |
| **Staff applications** | A questionnaire for moderators and administrators, review with buttons, a voice channel for the interview |
| **Family** | For GTA RP and similar games: family applications, HR, a probation period, a vehicle pool and contracts: gathering a crew on a timer, shares of bills and money, a shadow list, a weekly report |
| **Protection** | Flood, repeats, mass mentions, phishing links, raids, new accounts |
| **Ideas and hall of fame** | Ideas with voting, best messages by reactions, a weekly digest, `/remind` reminders |
| **Photo-only channels** | In "screenshots" channels the bot deletes messages without pictures |
| **Member counter** | A voice channel with the number of members |
| **18+ channels** | Closed channels for girls and boys aged 18 and over, access based on the questionnaire data |
| **News forwarding** | Copies posts from a channel of another server to your channel |
| **No thread messages** | Removes the system "started a thread" message in all channels; the thread itself stays |

Any feature can be turned off. A disabled feature is not loaded and does not create channels.

---

## What you need

- A computer with **Windows 10 or 11** that is on almost all the time: the bot works while the computer works.
  You can add more computers or a host, and then the bot never goes off.
- Your own Discord server where you are the owner or an administrator.
- 15 minutes. Python, FFmpeg and everything else is installed by the installer.

No Windows? The bot also runs on a Linux server or in Docker, see [hosting](#hosting-and-linux).

---

## Installation

### Step 1. Create the bot in Discord

1. Open [discord.com/developers/applications](https://discord.com/developers/applications) and sign in.
2. Click **New Application**, enter the bot's name and click **Create**.
3. Open the **Bot** section on the left:
   - click **Reset Token**, then **Copy**. This is the bot's key (token), you will need it in step 3.
     The key gives full access to the bot: do not show it to anyone;
   - below, in the **Privileged Gateway Intents** block, turn on **Server Members Intent** and
     **Message Content Intent**, then click **Save Changes**.
4. Optional: in **General Information** upload an avatar and a description for the bot.

### Step 2. Download and install

1. At the top of this page click **Code**, then **Download ZIP**.
2. Unpack the archive: right click → **Extract All** ("Извлечь всё").
3. In the unpacked folder double-click **`УСТАНОВИТЬ.bat`** (INSTALL.bat).
   If Windows shows "Windows protected your PC" ("Система Windows защитила ваш компьютер"), click **More info**
   ("Подробнее") → **Run anyway** ("Выполнить в любом случае").
4. Wait 5-10 minutes. The installer installs Python, FFmpeg, Deno and the bot's libraries and copies the bot to the
   folder `C:\Users\<name>\DiscordBot`. At the end the **control panel** opens and a shortcut appears on the desktop.

> **How to open the panel later.** The desktop shortcut or the file **`Запуск.bat`** (Launch.bat). It is in the bot's
> folder (`C:\Users\<name>\DiscordBot`) and in the downloaded folder. The downloaded `Запуск.bat` finds the
> installed bot by itself.

### Step 3. Connect the bot

The panel opens on the **Подключение** (Connection) section.

1. Paste the bot's key from step 1 and click **Проверить** (Check). The panel shows the bot's name and whether the
   required permissions are enabled.
2. Click **Пригласить** (Invite), choose your server and confirm. The bot needs administrator rights to create
   channels and roles.
3. Click **Проверить** (Check) again and choose the server in the list.
4. At the bottom of the window click **Сохранить** (Save) (or Ctrl+S).

### Step 4. Configure it for your server

Go through the sections on the left. Each is described in detail below, in the [Control panel](#control-panel).

- **Основное** (General) - the bot's name, the server name, the time zone.
- **Функции** (Features) - what to turn on and how to configure it.
- **Игры и отделы** (Games and departments) - the games for the questionnaire and their categories.
- **Роли** (Roles), **Каналы** (Channels) - names. If the server already has a role or channel with such a name, the
  bot uses the existing one.
- **Правила** (Rules) - the text of the server rules.
- **Оформление** (Appearance) - the background and colors of the new member card, with a preview.

Changes are remembered only after **Сохранить** (Save). Until then you can undo them with the **Отменить** (Cancel)
button at the bottom of the window.

### Step 5. Build the server

1. Open **Обслуживание** (Maintenance) → **Что создаст бот** (What the bot will create) → **Проверить** (Check). A list
   of missing roles and channels appears. Nothing is changed.
2. Click **Построить сервер** (Build the server). The bot creates what is missing and places the panels with buttons.
   It deletes nothing and does not touch existing channels.
3. In Discord open **Server Settings → Roles** and drag the bot's role as high as possible, under the owner's role.
   The bot can give only roles that are below its own.
4. Click **Построить сервер** (Build the server) once more: the bot arranges the roles in order.

### Step 6. Start the bot

Open **Обзор** (Overview) and click **Запустить** (Start). After a few seconds the status under the bot's name
changes to "Работает на этом ПК" (Running on this PC). After that the bot starts together with Windows by itself.

Check the result: join the server from a second account and go through the questionnaire as a newcomer.

---

## Control panel

The panel opens with the desktop shortcut or the `Запуск.bat` file. The sections are on the left, and under the bot's
name is its current state.
The theme follows Windows (light or dark); it can be changed in the "О программе" (About) section.

<p align="center">
  <img src="docs/manager_features.en.png" width="88%" alt="The Features section">
</p>

### Обзор (Overview)

The main screen: whether the bot is running and where, for how long without a break, the code version, when the
database was last saved. Buttons **Запустить** (Start), **Перезапустить** (Restart) and **Остановить** (Stop).

While the bot is not fully configured, a "Первые шаги" (First steps) list is shown here with a jump to the right
section. If there are several computers, you can see which of them are online and how loaded they are.

### Подключение (Connection)

- The bot's key: key check, a hint if permissions are missing.
- Choosing the server and inviting the bot.

The key is stored only on this computer (the `.env` file).

### Основное (General)

- The bot's name: shown in the panel, shortcuts and installers.
- The server name: used in greetings, rules and on pictures.
- The bot's nickname on the server.
- The time zone and its label, for example "20:30 (МСК)" (Moscow time).

### Функции (Features)

Each feature of the bot is a separate block with a switch. Expand the block to configure the details:

- **Levels** - how many messages are needed per level;
- **Birthdays** - what time to send congratulations;
- **Staff applications** - after how many days one can apply again;
- **Protection** - flood thresholds, timeouts, raid protection;
- **Music** - the VKontakte key for playlists;
- **News forwarding** - the list of source channels.

### Игры и отделы (Games and departments)

The list of games for the questionnaire: the emoji on the button, the name, the role, the department's additional
roles. For each game the bot creates a category with channels and a department administrator role. If a game already
has its own category, enter its ID: the bot does not rebuild it, it only adds the department administrator's rights.

### Роли (Roles)

- Names of the administration and member roles, gender roles.
- Roles for messages, achievements with conditions.
- Named roles with owners.
- "Who to give it to" hints for the admin panel.
- Roles of other bots that must stay below all others.

### Каналы (Channels)

Names of all categories and channels, grouped by feature. For important channels you can enter an ID: then the
channel can be renamed in Discord and the bot will still find it.

### Правила (Rules)

The text of the rules: an introduction, sections with items, punishments, a signature. Placeholders:

| Placeholder | What is inserted |
|---|---|
| `{server}` | the server name |
| `{games}` | the list of games |
| `{welcome}` | a link to the questionnaire channel |
| `{girls}`, `{boys}` | the 18+ channels |

The **Опубликовать в Discord** (Publish to Discord) button re-posts the rules in the rules channel.

### Оформление (Appearance)

The background, colors and captions of the new member card with a live preview. The same colors are used in the movie
cards.

### Компьютеры (Computers)

The mode of several computers and hosting. More in the [separate section](#several-computers-and-hosting).

### Обслуживание (Maintenance)

- Checking and building the server, publishing the rules.
- Updates: the code version, distribution to other computers, checking.
- Database backups.
- Autostart with Windows, a desktop shortcut, quick access to files.

### Журнал (Log)

Logs of the bot, the dispatcher and the panel itself. Search, an "Только ошибки" (Errors only) filter, real-time
updates.

### After saving

The bot applies the new settings after a restart. After **Сохранить** (Save) the panel offers **Перезапустить
сейчас** (Restart now). If there are several computers, the settings are immediately sent to the others as well.

---

## What the bot creates on the server

Names can be changed in the **Каналы** (Channels) section. If a channel with such a name already exists, the bot uses
it. The channel names are in Russian; the table gives translations.

| Category | Channels |
|---|---|
| **Information** | rules, start (the questionnaire), newcomers, news |
| **Chat** | general chat, memes; 18+ channels, if enabled |
| **Activity** | calendar, levels, achievements, ideas, best |
| **Voice** | room control, "Создать канал" (Create channel), member counter |
| **Game** (one per game) | news, chat, screenshots, "Создать канал" (Create channel) |
| **Movie theater** | poster, selection, movie hall |
| **Staff applications** | apply, applications, waiting for the interview |
| **Family** | if enabled |
| **Admin** | admin panel, mini-panel, moderator panel, chats, logs, ratings, movie settings |

Roles: member, newcomer without a questionnaire, chief admin, chief moderator, administration, moderator, gender
roles, game roles and department administrators, levels, achievements, birthday person, movie buff.

Permissions:

- a newcomer without a questionnaire sees only the rules, the questionnaire channel and the greetings;
- a game's category is seen only by those who chose that game;
- a department administrator moderates only their own department;
- the admin area is seen only by the administration and the chief moderator; moderators see their own moderator panel
  and moderator chat.

---

## Several computers and hosting

The bot can be installed on several computers (yours, your friends' - up to five and more) and on a host. Exactly
**one copy** works at any time:

- if the computer the bot runs on goes off, in about a minute the bot continues on another one;
- **the freest computer** (on by default): each computer reports its load. If someone starts playing on the computer
  with the bot and it is heavily loaded while another is noticeably freer, the bot moves there. The move happens no
  more often than once in 10 minutes and never during music;
- without this mode the bot works strictly by **queue number**: No. 1 always takes the bot, No. 2 stands in for it;
- the **"Только по кнопке"** (Button only) mode: such a computer never takes the bot by itself. The bot moves to it only
  if you click **Забрать бота сюда** (Take the bot here);
- the database (levels, birthdays, movies), the settings and the updates move together with the bot.

All this goes through the private service channel `bot-sync` on your server, without third-party services.

<p align="center">
  <img src="docs/manager_computers.en.png" width="88%" alt="The Computers section">
</p>

**How to enable it**

1. The **Компьютеры** (Computers) section → **Включить синхронизацию** (Enable synchronization), then agree to
   restart the bot.
2. In the "Установщик для другого компьютера" (Installer for another computer) block enter the name, type, queue
   number and mode, and click **Собрать на рабочий стол** (Build to desktop).
3. Hand the archive to that computer in person (a flash drive, a private message): it contains the bot's key.
4. There, unpack the archive and run `УСТАНОВИТЬ.bat`. Nothing else is needed.

**You can manage from any computer.** The "Компьютеры" (Computers) section shows all computers: where the bot works,
who is on standby, who is offline and how loaded each is. The buttons work wherever the bot is:

| Button | What it does |
|---|---|
| Перезапустить бота (Restart the bot) | restarts the bot where it currently runs |
| Забрать бота на этот компьютер (Take the bot to this computer) | moves the bot here and pins it: the queue and the load do not apply |
| Вернуть по приоритету (Return by priority) | removes the pin |
| Опубликовать обновление (Publish the update; "Обслуживание" (Maintenance) section) | sends the code and settings to all computers |

In Discord the `/status` command shows the same.

### Hosting and Linux

The bot also works without Windows: on a VPS, in Docker or on a host with a bot panel. The host can be one of the
computers in the queue (for example, an always-on No. 1) or the only place where the bot runs.

In the **Компьютеры** (Computers) section choose the type "Хостинг или сервер" (Host or server) and build the archive.
Inside is `ПРОЧТИ-ХОСТИНГ.txt` (READ-HOSTING.txt):

| Option | How to run |
|---|---|
| **VPS** (Ubuntu, Debian) | unpack and run `bash install/install.sh`: the script installs everything and enables autostart (the `discord-bot` service) |
| **Docker** | `docker compose up -d --build` |
| **Host with a panel** (Pterodactyl and similar) | upload the files, the startup file is `supervisor.py`, the dependencies are `requirements.txt` |

If synchronization is not enabled, the bot will work only on the host. On your own computer it then has to be stopped,
otherwise two bots will start.

It is also possible without the archive: copy `.env.example` to `.env` and enter the bot's key and the server ID. The
name and the queue number are set with the environment variables `HOST_NAME` and `HOST_PRIORITY`.

---

## Bot commands

Most features work with buttons in channels: the questionnaire, the admin panel, rooms, the movie theater.

| For everyone | |
|---|---|
| `/play` `/genre` `/radio` `/skip` `/pause` `/queue` `/volume` `/stop` | music |
| `/picks` (`mine: True` for your own) | song collections: the shared one and yours |
| `/contracts-report` | family contracts for a week: bills, money, treasury |
| `/cinema-remote` | cinema hall remote (quiet mode and giving the floor are for hosts) |
| `/room ...` | your own voice room: name, limit, lock, invite, kick |
| `/rank` `/top` `/achievements` | level, top, achievements |
| `/birthday set` `/birthday list` `/birthday privacy` | birthdays |
| `/remind` | a reminder: `30м`, `2ч`, `1д` or `18:30` (minutes, hours, days) |

| For the administration | |
|---|---|
| `/setup` | build or finish building the server (the same as in the panel) |
| `/setup-check` | show what `/setup` will create, without changing anything |
| `/rules` | re-post the rules |
| `/panels` | re-post the questionnaire panel |
| `/dept-admin add` / `remove` | appoint or remove a department administrator |
| `/birthday add` / `remove` | a birthday for a member |
| `/digest` | the week's summary right now |
| `/status` | where the bot runs, all computers |
| `/welcome-test` | the greeting card on yourself |

---

## Updating

Download the new ZIP from this page and copy the files into the bot's folder, replacing. **Do not replace**:

- `.env`, `settings.json`, `rules.json`, `host.json`;
- `bot.db`;
- the `runtime` folder.

Then in the panel: **Обзор → Перезапустить** (Overview → Restart).

If there are several computers, update one and click **Обслуживание → Опубликовать обновление** (Maintenance →
Publish the update): the others update themselves within a minute.

---

## Troubleshooting

| Problem | What to do |
|---|---|
| The bot is offline | **Обзор → Запустить** (Overview → Start). Details are in the **Журнал** (Log) section |
| "Ключ не подходит" (The key does not fit) | On the portal: Bot → **Reset Token**, paste the new key into **Подключение** (Connection) |
| The bot does not see members or the message text | Server Members Intent and Message Content Intent are not enabled (step 1). **Подключение** (Connection) shows which of them is off |
| The bot does not give roles | The bot's role must be above the roles it gives: Server Settings → Roles |
| No slash commands | Wait a minute after the first start and restart Discord (Ctrl+R) |
| YouTube: "Sign in to confirm you're not a bot" | YouTube blocks the bot's server (most often on hosting). The bot then looks for the song on VK and SoundCloud by itself. To get YouTube back: sign in to YouTube in a browser, export the cookies to `cookies.txt` with an extension such as "Get cookies.txt LOCALLY", put the file next to the bot and set its path in **Функции → Музыка → Cookies YouTube** (`YT_COOKIES` in `.env`) |
| VK music does not play | It needs a VKontakte key (**Функции → Музыка**). "Token is invalid" means you need a new key |
| A member rejoined and the questionnaire says "already filled in" | The bot now remembers the roles of members who leave and gives them back on return. It does not return admin or moderator roles: the administration gives those |
| Music does not play | The installer installs FFmpeg itself. If that failed: `winget install Gyan.FFmpeg` and reboot. The path to FFmpeg can be set in **Функции → Музыка** (Features → Music) |
| Pictures are not drawn after enabling without internet | Windows (Smart App Control) sometimes blocks the image library without a network. Restart the bot when the internet is back |
| Bot errors | The bot writes them to the log channel in the admin area and to the **Журнал** (Log) |

---

## Files and manual setup

Everything below is changed in the panel. The files are useful for a backup or for moving to another computer.

| File | What is in it |
|---|---|
| `Запуск.bat` | opens the control panel |
| `УСТАНОВИТЬ.bat` | installation or reinstallation on this computer |
| `settings.json` | your settings: only what differs from `settings.example.json` |
| `settings.example.json` | all settings with default values, do not change it |
| `rules.json` | the server rules if you changed them (otherwise `rules.example.json` is used) |
| `.env` | the bot's key, the server ID and synchronization service data - **do not show to anyone** |
| `host.json` | this computer's name, queue number and mode |
| `assets/welcome_bg.png` | your background of the new member card |
| `bot.db` | the database: levels, birthdays, movies; copies are in `runtime/backups` |

---

## Security

- The bot's key (`.env`) and the database (`bot.db`) are stored only on your computers and never get into git
  (see `.gitignore`).
- If the key might have leaked, click **Reset Token** on the portal and paste the new key into the panel.
- The bot deletes nothing on the server:
  - in existing channels it only **adds** the permissions of its own roles (newcomer without a questionnaire,
    department administrator) and does not touch other permissions;
  - it fully configures only its own service categories: the admin area and the game categories it created.

---

## For developers

- The bot is Python and discord.py. The entry point is `bot.py`, the features are in `cogs/`.
- The multi-computer dispatcher is `supervisor.py` and `sync.py`.
- The control panel is the `manager/` package (Tkinter and the sv-ttk theme). The panel's structure and design rules
  are described in [`manager/DEVELOPING.md`](manager/DEVELOPING.md).
- Checking a panel section without starting a real bot:
  `python -m manager.devtools check <section>`.
- Checking that every setting is editable in the panel: `python -m manager.coverage`.
- Tests: `python -m pytest tests` (contracts, player, rooms, cinema remote; no Discord needed).
- Player icons: `python tools/make_icons.py` draws `assets/icons/*.png`; the bot uploads them as application emojis.

## License

The code is [MIT](LICENSE). The Inter font is [SIL Open Font License 1.1](assets/fonts/Inter-OFL.txt).
The icons are Segoe Fluent Icons from Windows.
