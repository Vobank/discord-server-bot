"""Draw the card screenshots for the README in every README language: docs/welcome.png and docs/film.png in
English, docs/welcome.<lang>.png and docs/film.<lang>.png for the other languages (ru: the bot's own labels).

Run from the bot folder: python tools/make_screenshots.py [lang ...]
The cards come from the same code the bot uses (cogs/welcome_card.py, cogs/film_card.py); only the text differs.
Inter has no Chinese, Japanese or Korean letters, so for those languages the script draws with a Windows CJK font.
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import config  # noqa: E402
from cogs import film_card, welcome_card  # noqa: E402


def lang_text(title, subtitle, member_no, member_tag, film, name, server, movie, genres, badge, country, duration,
              description, greeting="{title}, {name}!"):
    """film: no_poster, no_genre, year, country, duration, watched, want, no_description."""
    keys = ("no_poster", "no_genre", "year", "country", "duration", "watched", "want", "no_description")
    return {
        "theme": {"welcome_title": title, "welcome_subtitle": subtitle},
        "welcome": {"greeting": greeting, "member_no": member_no, "member_tag": member_tag},
        "film": dict(zip(keys, film)),
        "name": name, "server": server,
        "movie": (movie, genres, badge,
                  {"year": "2014", "country": country, "duration": duration, "count": 4, "description": description}),
    }


TEXT = {
    "en": lang_text("WELCOME", "just joined {server}", "member #{n}", "MEMBER #{n}",
                    ("FILM", "MOVIE", "Year", "Country", "Length", "Already watched", "Want to watch",
                     "No description yet: add one with the Edit button."),
                    "Newcomer", "My server", "Interstellar", ["Sci-fi", "Drama"], "TONIGHT 8 PM", "USA, UK",
                    "2 h 49 min", "A team of explorers travels through a wormhole in space to find a new home "
                                  "for humanity."),
    "de": lang_text("WILLKOMMEN", "ist jetzt auf {server}", "Mitglied Nr. {n}", "MITGLIED #{n}",
                    ("FILM", "FILM", "Jahr", "Land", "Länge", "Schon gesehen", "Wollen sehen",
                     "Noch keine Beschreibung: über „Bearbeiten“ hinzufügen."),
                    "Neuling", "Mein Server", "Interstellar", ["Sci-Fi", "Drama"], "HEUTE 20:00", "USA, GB",
                    "2 Std. 49 Min.", "Ein Team von Forschern reist durch ein Wurmloch im All, um eine neue Heimat "
                                      "für die Menschheit zu finden."),
    "fr": lang_text("BIENVENUE", "vient de rejoindre {server}", "membre nº {n}", "MEMBRE #{n}",
                    ("FILM", "FILM", "Année", "Pays", "Durée", "Déjà vu", "Envie de voir",
                     "Pas encore de description : ajoutez-en une avec « Modifier »."),
                    "Nouveau", "Mon serveur", "Interstellar", ["Science-fiction", "Drame"], "CE SOIR 20 H",
                    "États-Unis, R.-U.", "2 h 49 min", "Une équipe d’explorateurs traverse un trou de ver dans "
                                                      "l’espace pour trouver un nouveau foyer à l’humanité."),
    "it": lang_text("BENVENUTO", "è appena entrato in {server}", "membro n. {n}", "MEMBRO #{n}",
                    ("FILM", "FILM", "Anno", "Paese", "Durata", "Già visto", "Da vedere",
                     "Nessuna descrizione: aggiungila con «Modifica»."),
                    "Nuovo arrivato", "Il mio server", "Interstellar", ["Fantascienza", "Drammatico"],
                    "STASERA ALLE 20", "USA, Regno Unito", "2 h 49 min",
                    "Un gruppo di esploratori attraversa un wormhole nello spazio per trovare una nuova casa "
                    "all’umanità."),
    "es": lang_text("BIENVENIDO", "acaba de unirse a {server}", "miembro n.º {n}", "MIEMBRO #{n}",
                    ("CINE", "PELÍCULA", "Año", "País", "Duración", "Ya vista", "Quieren verla",
                     "Aún no hay descripción: añádela con «Editar»."),
                    "Novato", "Mi servidor", "Interstellar", ["Ciencia ficción", "Drama"], "HOY A LAS 20:00",
                    "EE. UU., Reino Unido", "2 h 49 min",
                    "Un equipo de exploradores viaja a través de un agujero de gusano en el espacio para encontrar "
                    "un nuevo hogar para la humanidad."),
    "pl": lang_text("WITAJ", "dołącza do {server}", "członek nr {n}", "CZŁONEK #{n}",
                    ("KINO", "FILM", "Rok", "Kraj", "Czas", "Już obejrzane", "Chcą obejrzeć",
                     "Brak opisu: dodaj go przyciskiem „Edytuj”."),
                    "Nowicjusz", "Mój serwer", "Interstellar", ["Sci-fi", "Dramat"], "DZIŚ O 20:00",
                    "USA, Wielka Brytania", "2 godz. 49 min",
                    "Grupa badaczy wyrusza przez tunel czasoprzestrzenny, by znaleźć ludzkości nowy dom."),
    "tr": lang_text("Hoş geldin", "{server} sunucusuna katıldı", "{n}. üye", "ÜYE #{n}",
                    ("FİLM", "FİLM", "Yıl", "Ülke", "Süre", "İzlendi", "İzlemek isteyen",
                     "Henüz açıklama yok: «Düzenle» ile ekleyin."),
                    "Yeni üye", "Sunucum", "Yıldızlararası", ["BİLİM KURGU", "DRAM"], "BU AKŞAM 20:00",
                    "ABD, Birleşik Krallık", "2 sa 49 dk",
                    "Bir grup kâşif, insanlığa yeni bir yuva bulmak için uzaydaki bir solucan deliğinden geçer."),
    "ru": {"theme": {}, "welcome": {}, "film": {}, "name": "Новичок", "server": "Мой сервер",
           "movie": ("Интерстеллар", ["Фантастика", "Драма"], "СЕГОДНЯ В 20:00",
                     {"year": "2014", "country": "США, Великобритания", "duration": "2 ч 49 мин", "count": 4,
                      "description": "Команда исследователей отправляется через червоточину в космосе, чтобы найти "
                                     "человечеству новый дом."})},
    "pt-BR": lang_text("BEM-VINDO", "acabou de entrar em {server}", "membro nº {n}", "MEMBRO #{n}",
                       ("CINEMA", "FILME", "Ano", "País", "Duração", "Já assistido", "Querem assistir",
                        "Ainda sem descrição: adicione com “Editar”."),
                       "Novato", "Meu servidor", "Interestelar", ["Ficção científica", "Drama"], "HOJE ÀS 20H",
                       "EUA, Reino Unido", "2 h 49 min",
                       "Uma equipe de exploradores atravessa um buraco de minhoca no espaço para encontrar um novo "
                       "lar para a humanidade."),
    "uk": lang_text("ВІТАЄМО", "тепер з нами на сервері {server}", "ти {n}-й учасник", "УЧАСНИК #{n}",
                    ("КІНО", "ФІЛЬМ", "Рік", "Країна", "Тривалість", "Уже подивилися", "Хочуть подивитися",
                     "Опису поки немає: додайте його кнопкою «Редагувати»."),
                    "Новачок", "Мій сервер", "Інтерстеллар", ["Фантастика", "Драма"], "СЬОГОДНІ О 20:00",
                    "США, Велика Британія", "2 год 49 хв",
                    "Команда дослідників вирушає крізь червоточину в космосі, щоб знайти людству новий дім."),
    "ja": lang_text("ようこそ", "{server} に参加しました", "{n} 人目のメンバー", "メンバー #{n}",
                    ("映画", "映画", "公開年", "国", "上映時間", "視聴済み", "見たい",
                     "説明はまだありません。「編集」から追加できます。"),
                    "新メンバー", "マイサーバー", "インターステラー", ["SF", "ドラマ"], "今夜 20:00", "アメリカ、イギリス",
                    "2時間49分", "探検隊がワームホールを抜け、人類の新たな故郷を探す旅に出る。", "{title}、{name}さん！"),
    "zh-CN": lang_text("欢迎", "刚刚加入 {server}", "第 {n} 位成员", "成员 #{n}",
                       ("电影", "电影", "年份", "国家", "时长", "已看过", "想看",
                        "暂无简介：可通过“编辑”按钮添加。"),
                       "新成员", "我的服务器", "星际穿越", ["科幻", "剧情"], "今晚 20:00", "美国、英国",
                       "2小时49分钟", "一支探险队穿越太空中的虫洞，为人类寻找新的家园。", "{title}，{name}！"),
    "ko": lang_text("환영합니다", "{server}에 새로 왔어요", "{n}번째 멤버", "멤버 #{n}",
                    ("영화", "영화", "연도", "국가", "상영 시간", "이미 봤어요", "보고 싶어요",
                     "아직 설명이 없습니다. ‘편집’ 버튼으로 추가하세요."),
                    "새 멤버", "내 서버", "인터스텔라", ["SF", "드라마"], "오늘 밤 20:00", "미국, 영국", "2시간 49분",
                    "탐험대가 우주의 웜홀을 지나 인류의 새로운 터전을 찾아 나섭니다.", "{name}님, {title}!"),
}

# Inter has no CJK letters: Windows fonts for these languages (bold, regular).
CJK = {"ja": ("YuGothB.ttc", "YuGothM.ttc"), "zh-CN": ("msyhbd.ttc", "msyh.ttc"), "ko": ("malgunbd.ttf", "malgun.ttf")}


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
    img = img.convert("RGBA").quantize(256, method=Image.Quantize.FASTOCTREE)  # 3x smaller, looks the same
    img.save(path, "PNG", optimize=True)


def main(langs):
    docs = os.path.join(ROOT, "docs")
    saved = (dict(config.THEME), dict(welcome_card.LABELS), dict(film_card.LABELS), welcome_card.inter)
    face = avatar()
    for lang in langs or TEXT:
        t = TEXT[lang]
        config.THEME.update(t["theme"])
        welcome_card.LABELS.update(t["welcome"])
        film_card.LABELS.update(t["film"])
        if lang in CJK:
            bold, regular = (os.path.join(r"C:\Windows\Fonts", f) for f in CJK[lang])
            welcome_card.inter = lambda weight, size, b=bold, r=regular: ImageFont.truetype(
                b if weight in ("Bold", "SemiBold") else r, size)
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
        welcome_card.inter = saved[3]
        print(lang, "done")


if __name__ == "__main__":
    main(sys.argv[1:])
