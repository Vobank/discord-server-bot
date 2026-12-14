# Control panel: how it is built and how to write sections

**English** | [Русский](DEVELOPING.ru.md)

The program is `manager.pyw` (the `manager/` package). One window: a menu on the left, a section on the right, and a
bar at the bottom that appears with "Есть несохранённые изменения → Отменить / Сохранить" (There are unsaved changes →
Cancel / Save).

The panel UI is in Russian, so Russian labels in this document are kept as they are, with an English gloss in
parentheses.

```
manager/
  app.py        window, menu, notifications, dialogs, background tasks, saving
  theme.py      palettes, fonts (Inter from assets/fonts), Segoe Fluent Icons, ttk styles (sv_ttk)
  widgets.py    components: Group/Row/Expander, Switch, Entry, Combo, Spin, ColorButton, ListEditor, InfoBar...
  state.py      UI-free data: Store (draft), .env, host.json, bot status, commands, Discord API
  devtools.py   checking and snapshots of sections (always in the sandbox)
  pages/
    __init__.py list of sections (key, title, icon, group, module)
    base.py     the Page class and the bind_* bindings
    <module>.py a section: class View(Page)
```

## A section

```python
from .. import state
from .. import widgets as W
from ..theme import C, px
from .base import Page


class View(Page):
    description = "One sentence: what is configured here."

    def build(self):
        W.section(self.body, "Subheading", "Optional explanation.")
        g = W.Group(self.body)                       # a card with rows
        row = g.row("Name", "Explanation in small text.", "globe")   # icon: a name from theme.ICONS
        self.bind_entry(row.right, "s:bot.server_name", 28).pack(side="left")
        row = g.row("Enabled", icon="power")
        self.bind_switch(row.right, "s:modules.music").pack(side="left")

    def on_show(self):            # the section was opened
        ...

    def on_status(self, status):  # every 2 s: a dict from runtime/status.json, or None (the bot is not running on this PC)
        ...
```

A section's title, icon and place in the menu are set in `pages/__init__.py`, not in the class.

## Draft and paths

Everything that changes settings writes to the draft through `self.set(path, value)` or the `bind_*` bindings.
The user sees "Сохранить / Отменить" (Save / Cancel); files are written only on "Сохранить" (Save).

| Prefix | Where it is stored | Example |
|---|---|---|
| `s:` | settings.json (on top of settings.example.json) | `s:bot.name`, `s:channels.main.id`, `s:games` |
| `e:` | .env | `e:DISCORD_TOKEN`, `e:VK_TOKEN` |
| `h:` | host.json (this PC) | `h:name`, `h:priority`, `h:mode` |
| `r:` | rules.json | `r:intro`, `r:sections` |
| `x:` | special operations | `x:banner` = `keep` / `remove` / a path to an image |

`self.get(path, default)` returns the value from the draft, `self.saved(path)` the saved one.
**Bind a path in exactly one section**, otherwise two controls will drift apart.
Lists and dicts are replaced as a whole: `items = self.get("s:games", []); items.append(...); self.set("s:games", items)`.

Bindings (`pages/base.py`):

- `bind_entry(parent, path, width, kind="str"|"int"|"float"|"id"|"list", placeholder=, secret=, strip=, minimum=, maximum=)`
  - `id` is a Discord ID: digits (15-21) or empty, which gives `None`;
  - `list` is comma-separated, giving a list of strings;
  - an invalid value is highlighted and does not reach the draft.
- `bind_switch(parent, path, on_toggle=None)`: an "Вкл./Откл." (On/Off) switch on the right of a row.
- `bind_combo(parent, path, [(value, label), ...], width)`.
- `bind_spin(parent, path, frm, to, step, width)`.
- `bind_color(parent, path)`.
- `bind_text(parent, path, height, width, lines=False)`: multiline; `lines=True` gives a list of lines.

For tables, use `W.ListEditor(parent, page, path, columns, fields, to_row, to_form, from_form, new, noun=...)`:
a table plus "Добавить / Изменить / Удалить / ↑ / ↓" (Add / Edit / Delete / Up / Down); the form is `W.FormDialog`
(fields: `text`, `int`, `float`, `secret`, `color`, `bool`, `choice`, `multiline`). For an example, see the
«Игры и отделы» (Games and departments) section.

## Components (`widgets.py`)

- Layout:
  - `W.section(parent, title, description)`: a group subheading;
  - `W.Group(parent)` → `.row(title, description, icon)` / `.block()` (arbitrary content);
  - `W.Expander(parent, title, description, icon, expanded)` → `.right` (a switch in the header), `.row(...)`, `.block()`;
  - `W.Card(parent)` → `.content`;
  - `W.spacer(parent, h)`.
- Text:
  - `W.label(parent, text, role, color, wrap)`;
  - font roles: `caption`, `small`, `body`, `strong`, `body_large`, `subtitle`, `title`, `mono`;
  - colors: `text`, `text2`, `text3`, `accent`, `success`, `warning`, `error`.
- Buttons:
  - `W.button(parent, text, command, kind="default"|"accent", icon=None, tooltip=None)`: at most one accent button per group;
  - `W.IconButton(parent, icon, command, tooltip)`;
  - `W.LinkButton(parent, text, command)`.
- State:
  - `W.Dot(parent, color)`;
  - `W.Pill(parent, text, kind)`: `success`/`warning`/`error`/`info`/`neutral`;
  - `W.Meter(parent, width)` → `.set(0..100)`;
  - `W.InfoBar(parent, kind, title, message, actions, closable)`.
- Fields:
  - `W.Entry`, `W.Switch`, `W.Combo`, `W.Spin`, `W.ColorButton`;
  - `W.Table(parent, columns, height)` → `.set_rows(rows)`, `.selected()`.

Controls pick their style to match the background (page, card, or the nested block of an expander).
Use only `px(...)` for spacing (screen scaling ranges from 100 to 250%). Use only `C("...")` for colors, with no
hex values in sections.

## The window (`self.app`)

- Notifications and dialogs:
  - `notify(kind, title, message="", actions=[(text, function)], timeout=ms)`: a notification bar above the section;
  - `confirm(title, message, ok="Продолжить", danger=False) -> bool` (`ok` defaults to "Continue"), `message(title, text)`;
  - `prompt(title, label, initial="") -> str|None`, `form(title, fields, values) -> dict|None`.
- Tasks:
  - `run_task(title, state.tool_args("build_server.py", "--check"), description, on_done)`: a command with a live log;
  - `background(fn, on_done)`: runs `fn()` in a separate thread, and `on_done(result, error)` runs in the window.
    **Do not touch widgets from the thread.**
- Saving:
  - `ensure_saved(text) -> bool`: call before commands that read files (building the server, building the installer);
  - `save()`, `discard()`, `apply_changes()` (restarts the bot and pushes settings to the other PCs).
- State:
  - `goto(key)`, `status` (the latest status), `store`, `prefs` (this PC's program settings, a dict);
  - `discord_info` (the result of the key check, or the attribute is absent).

`state.py`: `read_status()`, `sync_enabled()`, `send_command("restart_bot"|"backup"|"check_update"|"stop"|"take_here"|"unpin")`,
`start_supervisor()`, `publish_update(note)`, `tool_args(script, *args)`, `open_path`, `open_url`, `tail(path, n)`,
`list_backups()`, `autostart_enabled()`, `set_autostart(on, name)`, `ensure_shortcut(name)`, `check_token(token)`,
`invite_url(app_id)`, `LOGS`, `APP`, `local_version()`.

## Checking

```
.venv\Scripts\python -m manager.devtools check <key>            # build a section with every bot status and in both themes
.venv\Scripts\python -m manager.devtools snap <key> --theme dark --pages 3   # snapshots (runtime/sandbox/snaps)
```

devtools always works in the sandbox (`MANAGER_SANDBOX=1`): commands to the bot, external programs, shortcuts and file
writes are not executed. Do not run the real `manager.pyw` or the scripts in `tools/` during development: the real
bot is running on this PC.

Edit files with the Write/Edit tools, not a bash heredoc: the shell mangles backslashes (`\n`, ``).

## Style (required)

The program must look like a product made by a designer, not a generated one.

- No emoji in the UI. Icons come only from `theme.ICONS` (Segoe Fluent Icons).
- Texts:
  - short and calm, addressing the user formally («вы»): no exclamation marks, no "Отлично!" (Great!), "Супер"
    (Super), "✨", "🚀";
  - capitalize only the first letter: «Пересылка новостей» (News forwarding), not «Пересылка Новостей»;
  - a row's title is a noun or a short action: «Ключ бота» (Bot key), «Запускать вместе с Windows» (Start with Windows);
  - the description is one sentence saying what it is and why, without repeating the title;
  - buttons are verbs: «Сохранить» (Save), «Проверить» (Check), «Открыть папку» (Open folder). Not "Нажмите здесь" (Click here).
  - Use the same terms everywhere: «бот» (bot), «сервер» (server), «канал» (channel), «роль» (role), «компьютер»
    (computer; "ПК", PC, in short places), «ключ бота» (bot key; not «токен» (token) in titles, though «токен» is
    fine in an explanation), «функции» (features, the bot's modules).
  - Numbers come with units: «10 мин» (10 min), «2 дн.» (2 days), «300 сообщений» (300 messages).
- One accent button per group, for the main action. Dangerous actions (stopping the bot, deleting) need confirmation.
- Never leave empty states empty: «Пока нет резервных копий. Они появятся после первого запуска бота» (No backups
  yet. They will appear after the bot's first run).
- Errors in plain language, with a way out: what happened and what to do.
