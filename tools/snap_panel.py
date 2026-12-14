"""Control panel screenshots for the README in every README language.

The panel itself is in Russian. For the README pages in other languages the text on the screen is swapped for a
translation from tools/panel_i18n/<lang>.json right before the snapshot, so a reader sees what each part of the window is.

  python tools/snap_panel.py dump              - print the Russian strings visible on the README screens
  python tools/snap_panel.py snap [lang ...]   - docs/manager_<screen>.<lang>.png (Russian: docs/manager_<screen>.png)

Runs in the sandbox (manager.devtools): the bot and its files are not touched. On Windows the windows are opened on
a separate hidden desktop, so nothing appears on the screen or in the taskbar while the snapshots are taken.
"""
import ctypes
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
os.environ["MANAGER_QUIET"] = "1"  # no sandbox banner on the screenshots
HIDDEN = "BOT_SNAP_LOG"  # set in the copy of this script that runs on the hidden desktop
DESKTOP = "bot-readme-snapshots"


def run_hidden(argv: list[str]) -> int:
    """Run this script again on a hidden desktop, wait for it and print what it wrote."""
    from ctypes import wintypes
    import subprocess
    import tempfile

    user32, kernel32 = ctypes.windll.user32, ctypes.windll.kernel32
    user32.CreateDesktopW.restype = wintypes.HANDLE
    desk = user32.CreateDesktopW(DESKTOP, None, None, 0, 0x10000000, None)  # GENERIC_ALL
    if not desk:
        raise OSError("CreateDesktopW failed")

    class STARTUPINFO(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("lpReserved", wintypes.LPWSTR), ("lpDesktop", wintypes.LPWSTR),
                    ("lpTitle", wintypes.LPWSTR), ("dwX", wintypes.DWORD), ("dwY", wintypes.DWORD),
                    ("dwXSize", wintypes.DWORD), ("dwYSize", wintypes.DWORD), ("dwXCountChars", wintypes.DWORD),
                    ("dwYCountChars", wintypes.DWORD), ("dwFillAttribute", wintypes.DWORD),
                    ("dwFlags", wintypes.DWORD), ("wShowWindow", wintypes.WORD), ("cbReserved2", wintypes.WORD),
                    ("lpReserved2", ctypes.c_void_p), ("hStdInput", wintypes.HANDLE),
                    ("hStdOutput", wintypes.HANDLE), ("hStdError", wintypes.HANDLE)]

    class PROCESS_INFORMATION(ctypes.Structure):
        _fields_ = [("hProcess", wintypes.HANDLE), ("hThread", wintypes.HANDLE),
                    ("dwProcessId", wintypes.DWORD), ("dwThreadId", wintypes.DWORD)]

    fd, log = tempfile.mkstemp(suffix=".log")
    os.close(fd)
    env = dict(os.environ, **{HIDDEN: log})
    block = "".join(f"{k}={v}\0" for k, v in env.items()) + "\0"
    si, pi = STARTUPINFO(), PROCESS_INFORMATION()
    si.cb = ctypes.sizeof(si)
    si.lpDesktop = DESKTOP
    cmd = subprocess.list2cmdline([sys.executable, os.path.abspath(__file__), *argv])
    flags = 0x08000000 | 0x00000400  # CREATE_NO_WINDOW | CREATE_UNICODE_ENVIRONMENT
    ok = kernel32.CreateProcessW(None, ctypes.create_unicode_buffer(cmd), None, None, False, flags,
                                 ctypes.create_unicode_buffer(block), ROOT, ctypes.byref(si), ctypes.byref(pi))
    if not ok:
        user32.CloseDesktop(desk)
        raise OSError(f"CreateProcessW failed: {kernel32.GetLastError()}")
    kernel32.WaitForSingleObject(pi.hProcess, 0xFFFFFFFF)
    code = wintypes.DWORD()
    kernel32.GetExitCodeProcess(pi.hProcess, ctypes.byref(code))
    kernel32.CloseHandle(pi.hProcess)
    kernel32.CloseHandle(pi.hThread)
    user32.CloseDesktop(desk)
    with open(log, encoding="utf-8", errors="replace") as f:
        sys.stdout.write(f.read())
    os.remove(log)
    return code.value


if sys.platform == "win32" and __name__ == "__main__" and not os.getenv(HIDDEN):
    sys.exit(run_hidden(sys.argv[1:]))
if os.getenv(HIDDEN):
    sys.stdout = sys.stderr = open(os.environ[HIDDEN], "w", encoding="utf-8", buffering=1)

from manager import devtools  # noqa: E402  (switches the manager to the sandbox)
from manager.app import App  # noqa: E402

SCREENS = ("overview", "features", "computers")
BOT_NAME = "Бот сервера"
I18N = os.path.join(ROOT, "tools", "panel_i18n")
CYRILLIC = re.compile("[А-Яа-яЁё]")
App.bot_name = lambda self: BOT_NAME


def widgets(root):
    stack = [root]
    while stack:
        w = stack.pop()
        yield w
        stack.extend(w.winfo_children())


def texts(app):
    """(widget, canvas item or None, text) for every piece of text in the window."""
    for w in widgets(app):
        try:
            t = w.cget("text")
        except Exception:
            t = None
        if isinstance(t, str) and t:
            yield w, None, t
        if w.winfo_class() == "Canvas":
            for item in w.find_all():
                if w.type(item) == "text":
                    yield w, item, w.itemcget(item, "text")


def translate(app, table: dict) -> set:
    """Swap every known string; return the Russian strings that had no translation."""
    missing = set()
    for w, item, t in list(texts(app)):
        if not CYRILLIC.search(t) or re.match(r"\d\d:\d\d:\d\d ", t):  # log lines are not on the shots
            continue
        new = table.get(t)
        if new is None:
            missing.add(t)
            continue
        if item is None:
            w.configure(text=new)
        else:
            w.itemconfigure(item, text=new)
    app.title(table.get(app.title(), app.title()))
    return missing


def build(key):
    app = devtools.make_app(key, "dark")
    app.geometry("1240x820+30+30")
    app.status = devtools.STATUSES["active"]
    app.read_status = lambda: devtools.STATUSES["active"]
    app.lower()
    devtools.pump(app, 0.8)
    page = app.pages.get(key)
    if page:
        page.on_status(app.status)
    app.update_nav_status()
    devtools.pump(app, 0.6)
    return app


def dump():
    seen = []
    for key in SCREENS:
        app = build(key)
        seen.append(app.title())
        for _, _, t in texts(app):
            if CYRILLIC.search(t) and t not in seen:
                seen.append(t)
        app.destroy()
    print(json.dumps(seen, ensure_ascii=False, indent=1))


def snap(langs):
    tables = {}
    for path in sorted(glob.glob(os.path.join(I18N, "*.json"))):
        with open(path, encoding="utf-8") as f:
            tables[os.path.basename(path)[:-5]] = json.load(f)
    for lang in langs or ["ru", *tables]:
        for key in SCREENS:
            app = build(key)
            if lang != "ru":
                missing = translate(app, tables[lang])
                devtools.pump(app, 0.3)
                if missing:
                    print(f"{lang}/{key}: no translation for {sorted(missing)}", file=sys.stderr)
            suffix = "" if lang == "ru" else f".{lang}"
            devtools.capture(app, os.path.join(ROOT, "docs", f"manager_{key}{suffix}.png"))
            app.destroy()
        print(lang, "done")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["dump"]:
        dump()
    elif args[:1] == ["snap"]:
        snap(args[1:])
    else:
        print(__doc__)
