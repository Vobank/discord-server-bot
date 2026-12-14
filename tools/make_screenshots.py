"""Draw the card screenshots for the README: docs/welcome.png and docs/film.png with English labels,
docs/welcome.ru.png and docs/film.ru.png with the bot's own Russian labels.

Run from the bot folder: python tools/make_screenshots.py
The cards come from the same code the bot uses (cogs/welcome_card.py, cogs/film_card.py); only the text differs.
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from PIL import Image, ImageDraw  # noqa: E402

import config  # noqa: E402
from cogs import film_card, welcome_card  # noqa: E402

TEXT = {
    "en": {
        "theme": {"welcome_title": "WELCOME", "welcome_subtitle": "just joined {server}"},
        "welcome": {"member_no": "member #{n}", "member_tag": "MEMBER #{n}"},
        "film": {"no_poster": "FILM", "no_genre": "MOVIE", "year": "Year", "country": "Country",
                 "duration": "Length", "watched": "Already watched", "want": "Want to watch",
                 "no_description": "No description yet: add one with the Edit button."},
        "name": "Newcomer", "server": "My server",
        "movie": ("Interstellar", ["Sci-fi", "Drama"], "TONIGHT 8 PM",
                  {"year": "2014", "country": "USA, UK", "duration": "2 h 49 min", "count": 4,
                   "description": "A team of explorers travels through a wormhole in space to find a new home "
                                  "for humanity."}),
    },
    "ru": {
        "theme": {}, "welcome": {}, "film": {},
        "name": "Новичок", "server": "Мой сервер",
        "movie": ("Интерстеллар", ["Фантастика", "Драма"], "СЕГОДНЯ В 20:00",
                  {"year": "2014", "country": "США, Великобритания", "duration": "2 ч 49 мин", "count": 4,
                   "description": "Команда исследователей отправляется через червоточину в космосе, чтобы найти "
                                  "человечеству новый дом."}),
    },
}


def avatar() -> bytes:
    """A neutral placeholder avatar: a person silhouette on a purple gradient."""
    size = 512
    img = Image.new("RGB", (size, size))
    d = ImageDraw.Draw(img)
    for y in range(size):
        t = y / size
        d.line((0, y, size, y), fill=(int(98 + 60 * t), int(76 - 10 * t), int(200 - 60 * t)))
    d.ellipse((176, 110, 336, 270), fill=(236, 232, 255))
    d.ellipse((96, 300, 416, 620), fill=(236, 232, 255))
    out = io.BytesIO()
    img.save(out, "PNG")
    return out.getvalue()


def save(path: str, png: bytes, width: int = 1100):
    """Save a card scaled down to the README width, so the repository stays small."""
    img = Image.open(io.BytesIO(png))
    if img.width > width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    img.save(path, "PNG", optimize=True)


def main():
    docs = os.path.join(ROOT, "docs")
    saved = (dict(config.THEME), dict(welcome_card.LABELS), dict(film_card.LABELS))
    face = avatar()
    for lang, t in TEXT.items():
        config.THEME.update(t["theme"])
        welcome_card.LABELS.update(t["welcome"])
        film_card.LABELS.update(t["film"])
        suffix = "" if lang == "en" else f".{lang}"
        save(os.path.join(docs, f"welcome{suffix}.png"), welcome_card.render(face, t["name"], 42, t["server"]))
        title, genres, badge, info = t["movie"]
        save(os.path.join(docs, f"film{suffix}.png"), film_card.render(title, genres, "", badge, None, info=info))
        config.THEME.clear()
        config.THEME.update(saved[0])
        welcome_card.LABELS.clear()
        welcome_card.LABELS.update(saved[1])
        film_card.LABELS.clear()
        film_card.LABELS.update(saved[2])
    print("docs/welcome.png, docs/film.png, docs/welcome.ru.png, docs/film.ru.png")


if __name__ == "__main__":
    main()
