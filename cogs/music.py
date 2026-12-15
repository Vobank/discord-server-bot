"""Музыка: поиск по названию (YouTube → SoundCloud) или ссылка с любого сайта, который знает yt-dlp
(YouTube, SoundCloud, VK видео, Twitch, Bandcamp и ещё 1000+). Не помнишь название — ИИ угадает песню
по описанию или строчке (ai.py). Радиостанции — /radio или кнопка 📻.
Подборки (таблица song_picks): общая — сюда сами попадают все песни, которые играли на сервере, и личная у
каждого (⭐ в плеере). /picks: включить вперемешку, добавить, убрать.
Плеер — одна карточка (components v2): обложка, название, длительность и кнопки в одном блоке.
Управлять можно только сидя в одном голосовом канале с ботом. Карточка — в чате этого канала.
Когда бот уходит из канала, его сообщения о песнях удаляются."""
import asyncio
import contextlib
import logging
import os
import random
import re
import shutil
import tempfile
import time
from collections import deque
from dataclasses import dataclass, field

import discord
import yt_dlp
from discord import app_commands
from discord.ext import commands

import ai
import db
import perms
import vk_music
from cogs import achievements
from utils import fmt_duration

log = logging.getLogger(__name__)

FFMPEG = os.getenv("FFMPEG_PATH") or "ffmpeg"
FFMPEG_OPTS = {
    "before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
    "options": "-vn",
}
YDL_OPTS = {
    "format": "bestaudio/best",
    "noplaylist": True,
    "quiet": True,
    "no_warnings": True,
    "source_address": "0.0.0.0",
}
# YouTube всё чаще требует «войти и подтвердить, что не бот» с серверов. Помогает файл cookies
# (YT_COOKIES в .env — путь к cookies.txt, как его получить — в README). Без него YouTube, заблокировав нас,
# на час уходит в конец очереди поиска, а треки ищутся в ВК и на SoundCloud.
_cookies = os.getenv("YT_COOKIES")
if _cookies:
    _cookies = _cookies if os.path.isabs(_cookies) else os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), _cookies)
    if os.path.exists(_cookies):
        YDL_OPTS["cookiefile"] = _cookies
    else:
        log.warning("YT_COOKIES: файла %s нет — YouTube без cookies", _cookies)
YT_PAUSE = 60 * 60
_yt_blocked_until = 0.0

# Где искать по названию — по очереди, пока не найдётся
# SoundCloud: первые результаты часто под DRM — берём несколько и играем первый открывшийся
SEARCH_SOURCES = [("YouTube", "ytsearch1:"), ("SoundCloud", "scsearch3:")]


def bot_check(e: Exception) -> bool:
    text = str(e)
    return "Sign in to confirm" in text or "not a bot" in text


def note_yt_error(e: Exception):
    global _yt_blocked_until
    if bot_check(e):
        _yt_blocked_until = time.monotonic() + YT_PAUSE
        log.warning("YouTube просит подтвердить, что мы не бот — на час ищу в других местах")


def search_order() -> list[tuple[str, str]]:
    """Источники поиска: YouTube → ВК (если есть токен) → SoundCloud; заблокированный YouTube — в конец."""
    yt, sc = SEARCH_SOURCES
    order = [yt, ("ВКонтакте", "vk:"), sc] if vk_music.ready() else [yt, sc]
    if time.monotonic() < _yt_blocked_until:
        order.remove(yt)
        order.append(yt)
    return order


def explain(e: Exception) -> str:
    """Понятная ошибка вместо простыни yt-dlp."""
    text = str(e)
    if bot_check(e):
        return ("YouTube не пускает сервер бота («подтвердите, что вы не бот»). Попробуй название песни — "
                "найду в ВК или на SoundCloud. Администратору: добавьте YT_COOKIES (см. README).")
    if isinstance(e, NotFoundElsewhere):
        return (f"YouTube не пускает сервер бота, а «{text}» в ВК и на SoundCloud я не нашёл — чужую песню "
                "ставить не стал. Попробуй написать название по-другому.")
    if isinstance(e, vk_music.VKError):
        return f"ВК: {text}"
    if "Private video" in text or "private" in text.lower():
        return "Это видео закрыто автором."
    if "Unsupported URL" in text:
        return "Эту ссылку я открыть не умею."
    if "Video unavailable" in text or "not available" in text:
        return "Видео недоступно (удалено или закрыто в этой стране)."
    first = text.replace("ERROR: ", "").split("\n")[0]
    return f"Не получилось: {first[:200]}"


def vk_track(i: dict, source: str = "ВКонтакте") -> "Track":
    return Track(title=f"{i['artist']} — {i['title']}", page_url=None, duration=i["duration"], source=source,
                 thumbnail=i["cover"], author=i["artist"], query=f"{i['artist']} - {i['title']}",
                 stream_url=i.get("url"), vk_id=i.get("id"))
STREAM_TTL = 30 * 60  # ссылки на поток протухают — старше 30 мин получаем заново
COLOUR = discord.Colour.orange()
PANEL_RGB = (88, 101, 242)  # полоска карточки плеера — единственный акцентный цвет
LOOP_NAMES = {"off": "выкл", "track": "🔂 трек", "queue": "🔁 очередь"}


YDL_LIST_OPTS = {**YDL_OPTS, "extract_flat": "in_playlist"}  # плейлисты: только список, без загрузки
# поиск на SoundCloud: результат под DRM не роняет весь поиск, а просто пропускается
SC_OPTS = {**YDL_OPTS, "ignoreerrors": True}


@contextlib.contextmanager
def youtube_dl(opts: dict):
    """yt-dlp, закрываясь, перезаписывает файл cookies. Песни грузятся параллельно — каждой своя копия,
    иначе общий файл можно испортить."""
    cookies = opts.get("cookiefile")
    if not cookies:
        with yt_dlp.YoutubeDL(opts) as ydl:
            yield ydl
        return
    fd, tmp = tempfile.mkstemp(prefix="yt-cookies-", suffix=".txt")
    os.close(fd)
    try:
        shutil.copyfile(cookies, tmp)
        with yt_dlp.YoutubeDL({**opts, "cookiefile": tmp}) as ydl:
            yield ydl
    finally:
        with contextlib.suppress(OSError):
            os.remove(tmp)
MAX_PLAYLIST = 100

GENRES = ["Фонк", "Рэп", "Русский рэп", "Рок", "Русский рок", "Поп", "Lo-fi", "EDM", "Хаус", "Техно",
          "Дрилл", "Метал", "Панк", "Джаз", "Классика", "Шансон", "Хип-хоп 90-х", "K-pop", "Аниме опенинги",
          "Музыка для игр", "Синтвейв", "Drum and Bass", "Реггетон", "Инди"]

# Радиостанции: (название, эмодзи, поток). Не больше 25 — столько влезает в список Discord.
RADIO = [
    ("Европа Плюс", "🌍", "https://ep256.hostingradio.ru:8052/europaplus256.mp3"),
    ("Русское Радио", "🎙️", "https://rusradio.hostingradio.ru/rusradio128.mp3"),
    ("Радио Рекорд", "🔴", "https://radiorecord.hostingradio.ru/rr_main96.aacp"),
    ("Record Фонк", "🚗", "https://radiorecord.hostingradio.ru/phonk96.aacp"),
    ("Record Russian Mix", "🪩", "https://radiorecord.hostingradio.ru/rus96.aacp"),
    ("Record Рок", "🎸", "https://radiorecord.hostingradio.ru/rock96.aacp"),
    ("Record Lo-fi", "☕", "https://radiorecord.hostingradio.ru/lofi96.aacp"),
    ("DFM", "💃", "https://dfm.hostingradio.ru/dfm96.aacp"),
    ("Хит FM", "🔥", "https://hitfm.hostingradio.ru/hitfm128.mp3"),
    ("Maximum", "⚡", "https://maximum.hostingradio.ru/maximum128.mp3"),
    ("Наше Радио", "🤘", "https://nashe1.hostingradio.ru/nashe-128.mp3"),
    ("Rock FM", "🪨", "https://nashe1.hostingradio.ru/rock-128.mp3"),
    ("Ретро FM", "📼", "https://retro.hostingradio.ru:8043/retro256.mp3"),
    ("Дорожное радио", "🛣️", "https://dorognoe.hostingradio.ru/dorognoe"),
    ("Радио Шансон", "🎻", "https://chanson.hostingradio.ru:8041/chanson128.mp3"),
    ("Lo-fi (laut.fm)", "🌙", "https://lofi.stream.laut.fm/lofi"),
]


@dataclass
class Track:
    title: str | None
    page_url: str | None          # ссылка на трек; None — ещё не найден (тогда ищем по query)
    duration: int | None
    source: str
    author: str | None = None
    thumbnail: str | None = None
    query: str | None = None      # «исполнитель - название» для треков из ВК
    stream_url: str | None = None
    requester: discord.Member | None = None
    fetched_at: float = field(default_factory=time.monotonic)
    live: bool = False            # радио: поток бесконечный, ссылка не протухает
    vk_id: str | None = None      # трек ВК: свежую ссылку на звук берём по id
    pick_key: str | None = None   # трек из подборки: как он там записан (ссылка могла смениться при поиске)

    @property
    def name(self) -> str:
        return self.title or self.query or "Без названия"

    @property
    def link(self) -> str:
        return f"[{self.name}]({self.page_url})" if self.page_url else self.name

    def needs_refresh(self) -> bool:
        if self.live:
            return not self.stream_url
        return not self.stream_url or time.monotonic() - self.fetched_at > STREAM_TTL

    def refresh(self):
        """Получить ссылку на поток (блокирующая). ВК — по id; ссылка не открылась — ищем по названию."""
        if self.vk_id:
            try:
                if url := vk_music.fresh_url(self.vk_id):
                    self.stream_url, self.fetched_at = url, time.monotonic()
                    return
            except (vk_music.VKError, OSError, ValueError) as e:
                log.warning("ВК не отдал трек %s: %s", self.vk_id, e)
        name = self.query or (f"{self.author} - {self.title}" if self.author and self.title else self.title)
        targets = [self.page_url] if self.page_url else []
        targets += [p + name for _, p in search_order()] if name else []
        error = None
        with youtube_dl(YDL_OPTS) as ydl, youtube_dl(SC_OPTS) as sc:
            for target in targets:
                if target.startswith("vk:"):  # ВК ищем через его API, yt-dlp так не умеет
                    if not vk_music.ready():
                        continue
                    try:
                        found = vk_music.search(target[3:], count=3)
                    except vk_music.VKError as e:
                        log.warning("ВК: поиск «%s» не удался: %s", target[3:], e)
                        continue
                    if item := next((i for i in found if i["url"]), None):
                        self.stream_url, self.fetched_at = item["url"], time.monotonic()
                        self.vk_id = item["id"]
                        self.duration = self.duration or item["duration"]
                        self.thumbnail = self.thumbnail or item["cover"]
                        return
                    continue
                try:
                    info = (sc if target.startswith("scsearch") else ydl).extract_info(target, download=False)
                except yt_dlp.utils.DownloadError as e:
                    log.warning("Не удалось открыть %s: %s", target, e)
                    note_yt_error(e)
                    error = error or e
                    continue
                if info and info.get("entries"):
                    info = next((e for e in info["entries"] if e), None)
                if info:
                    self.stream_url = info["url"]
                    self.fetched_at = time.monotonic()
                    self.page_url = info.get("webpage_url") or self.page_url
                    self.title = self.title or info.get("title")
                    self.duration = self.duration or info.get("duration")
                    self.thumbnail = self.thumbnail or info.get("thumbnail")
                    self.author = self.author or info.get("uploader")
                    return
        raise error or RuntimeError("трек не найден")


def _thumb(info: dict) -> str | None:
    if info.get("thumbnail"):
        return info["thumbnail"]
    thumbs = info.get("thumbnails") or []
    return thumbs[-1]["url"] if thumbs else None


def _to_track(info: dict, source: str) -> Track:
    return Track(
        title=info.get("track") or info.get("title"),
        page_url=info.get("webpage_url") or info.get("url"),
        stream_url=info.get("url") if info.get("formats") else None,  # у плоских записей потока ещё нет
        duration=info.get("duration"),
        source=source,
        author=info.get("artist") or info.get("uploader") or info.get("channel"),
        thumbnail=_thumb(info),
    )


def resolve(query: str, strict: bool = False) -> tuple[str | None, list[Track]]:
    """Название/ссылка/плейлист -> (название плейлиста или None, треки). Блокирующая.
    strict — ищем ту самую песню (ссылку YouTube, который не пустил): берём только совпадение по исполнителю
    и названию (same_song), иначе лучше ничего, чем чужая песня с таким же названием."""
    if re.match(r"https?://", query):
        if vk_music.is_vk(query):
            name, items = vk_music.get_tracks(query, MAX_PLAYLIST)
            return name, [vk_track(i) for i in items]
        try:
            with youtube_dl(YDL_LIST_OPTS) as ydl:
                info = ydl.extract_info(query, download=False)
        except yt_dlp.utils.DownloadError as e:
            note_yt_error(e)
            playlist = "list=" in query and "watch?" not in query and "youtu.be/" not in query
            title = youtube_title(query) if bot_check(e) and not playlist else None
            if not title:
                raise
            log.info("YouTube не пустил, ищу «%s» в других местах", title)
            found = resolve(title, strict=True)
            if not found[1]:
                raise NotFoundElsewhere(title) from e
            return found
        source = info.get("extractor_key", "Ссылка")
        if info.get("entries") is not None:
            tracks = [_to_track(e, source) for e in info["entries"] if e][:MAX_PLAYLIST]
            return info.get("title") or "Плейлист", tracks
        return None, [_to_track(info, source)]

    with youtube_dl(YDL_OPTS) as ydl, youtube_dl(SC_OPTS) as sc:
        for name, prefix in search_order():
            if prefix == "vk:":
                try:
                    items = vk_music.search(query, count=5)
                except (vk_music.VKError, OSError, ValueError) as e:
                    log.warning("Поиск в ВК не удался: %s", e)
                    continue
                # ВК прячет звук у части треков — берём первый, который можно проиграть
                if item := next((i for i in items if i["url"] and (not strict or same_song(
                        query, f"{i['artist']} - {i['title']}"))), None):
                    return None, [vk_track(item)]
                continue
            try:
                if strict:  # нужна именно эта песня — смотрим больше вариантов
                    prefix = prefix.replace("search1:", "search5:").replace("search3:", "search5:")
                info = (sc if prefix.startswith("scsearch") else ydl).extract_info(prefix + query, download=False)
            except yt_dlp.utils.DownloadError as e:
                log.warning("Поиск в %s не удался: %s", name, e)
                note_yt_error(e)
                continue
            entries = [e for e in (info or {}).get("entries") or [] if e]
            if strict:
                entries = [e for e in entries if same_song(query, " - ".join(
                    filter(None, (e.get("artist") or e.get("uploader") or e.get("channel"),
                                  e.get("track") or e.get("title")))))]
            if entries:
                return None, [_to_track(entries[0], name)]
    return None, []


class NotFoundElsewhere(Exception):
    """YouTube не пустил, а в других местах той же песни нет (чужую с похожим названием не ставим)."""


def song_query(title: str, channel: str | None) -> str:
    """«Ева» с канала «Combo Soul - Topic» → «Combo Soul - Ева». Без исполнителя по одному названию
    находится чужая песня (так вместо Combo Soul заиграла другая «Ева»)."""
    title = (title or "").strip()
    artist = re.sub(r"\s*(- Topic|VEVO|Official|Music)\s*$", "", channel or "", flags=re.I).strip()
    if not artist or re.search(r"\s[-–—]\s", title) or artist.lower() in title.lower():
        return title
    return f"{artist} - {title}"


def _words(text: str) -> list[str]:
    text = re.sub(r"[(\[][^)\]]*[)\]]", " ", text.lower().replace("ё", "е"))  # (Official Video), [Lyrics]
    return [w for w in re.findall(r"\w+", text) if len(w) > 1 or w.isdigit()]


def same_song(wanted: str, found: str) -> bool:
    """Похоже ли найденное («исполнитель - название») на то, что искали: почти все слова запроса на месте."""
    want, have = _words(wanted), " ".join(_words(found))
    if not want:
        return False
    hits = sum(1 for w in want if w in have)
    return hits / len(want) >= 0.75


def youtube_title(url: str) -> str | None:
    """«Исполнитель - Название» ролика без входа на YouTube (oEmbed отвечает и тогда, когда сам ролик
    не открывается). Исполнитель — из названия канала, если в названии ролика его нет."""
    if not re.search(r"(youtube\.com|youtu\.be)/", url):
        return None
    try:
        import requests
        data = requests.get("https://www.youtube.com/oembed", params={"url": url, "format": "json"}, timeout=10).json()
        return song_query(data.get("title") or "", data.get("author_name")) or None
    except (OSError, ValueError):
        return None


def search_genre(genre: str, count: int) -> list[Track]:
    """Подборка треков жанра: ищем на YouTube, отсекаем часовые миксы, перемешиваем."""
    found: dict[str, dict] = {}
    with youtube_dl(YDL_LIST_OPTS) as ydl:
        for q in (f"ytsearch80:{genre} трек", f"ytsearch50:{genre} song"):
            info = ydl.extract_info(q, download=False)
            for e in info.get("entries") or []:
                if e and 90 <= (e.get("duration") or 0) <= 600:
                    found.setdefault(e["id"], e)
            if len(found) >= count * 2:
                break
    entries = list(found.values())
    random.shuffle(entries)
    return [_to_track(e, f"Жанр: {genre}") for e in entries[:count]]


class GuildMusic:
    def __init__(self):
        self.queue: deque[Track] = deque()
        self.history: deque[Track] = deque(maxlen=20)
        self.current: Track | None = None
        self.channel: discord.abc.Messageable | None = None  # чат голосового канала
        self.panel: discord.Message | None = None
        self.view: discord.ui.LayoutView | None = None  # кнопки карточки — отпустить, когда карточка ушла
        self.volume = 0.5
        self.loop = "off"            # off / track / queue
        self.manual: str | None = None  # skip / back / stop — почему остановили трек
        self.messages: list[tuple[int, int]] = []  # (канал, сообщение) — удалим, когда бот уйдёт
        self.started = 0.0           # когда (monotonic) пошёл звук с позиции offset
        self.offset = 0.0            # с какой секунды трека запустили (перемотка)
        self.paused_at: float | None = None
        self.seek_to: float | None = None  # перемотка: с какой секунды перезапустить текущий трек
        self.seek_paused = False     # перемотали на паузе — после перезапуска снова пауза
        self.fail_streak = 0         # сколько треков подряд оборвались сразу
        self.lock = asyncio.Lock()

    def playing_from(self, offset: float):
        self.started, self.offset, self.paused_at = time.monotonic(), offset, None

    def paused(self):
        self.paused_at = time.monotonic()

    def resumed(self):
        if self.paused_at is not None:
            self.started += time.monotonic() - self.paused_at
            self.paused_at = None

    def position(self) -> float:
        """Сколько секунд трека уже прозвучало."""
        now = self.paused_at if self.paused_at is not None else time.monotonic()
        return self.offset + max(0.0, now - self.started)


def added_embed(track: Track, position: int) -> discord.Embed:
    embed = discord.Embed(title="💿 Добавлено в очередь", description=track.link, colour=COLOUR)
    embed.add_field(name="Автор", value=track.author or "—")
    embed.add_field(name="Длительность", value=f"`{fmt_duration(track.duration)}`")
    if position:
        embed.add_field(name="Место в очереди", value=f"#{position}")
    if track.thumbnail:
        embed.set_thumbnail(url=track.thumbnail)
    return embed


def queue_embed(st: GuildMusic) -> discord.Embed:
    lines = []
    if st.current:
        lines.append(f"▶️ **{st.current.name}** ({fmt_duration(st.current.duration)})")
    lines += [f"`{i}.` {t.name} ({fmt_duration(t.duration)})" for i, t in enumerate(list(st.queue)[:15], 1)]
    if len(st.queue) > 15:
        lines.append(f"…и ещё {len(st.queue) - 15}")
    return discord.Embed(title="📄 Очередь", description="\n".join(lines) or "Пусто", colour=COLOUR)


def same_channel(interaction: discord.Interaction) -> bool:
    vc = interaction.guild.voice_client
    voice = interaction.user.voice
    return bool(vc and voice and voice.channel == vc.channel)


NOT_WITH_BOT = "🎧 Управлять музыкой можно, только сидя в одном голосовом канале с ботом."


# Значки кнопок: монохромные эмодзи приложения (assets/icons, загружаются при запуске — sync_icons),
# пока их нет — обычные эмодзи.
ICON_FALLBACK = {
    "pl_shuffle": "🔀", "pl_voldown": "🔉", "pl_volup": "🔊", "pl_loop": "🔁", "pl_loop1": "🔂",
    "pl_back": "⏪", "pl_prev": "⏮️", "pl_pause": "⏸️", "pl_play": "▶️", "pl_next": "⏭️", "pl_fwd": "⏩",
    "pl_add": "➕", "pl_queue": "📄", "pl_star": "⭐", "pl_stop": "⏹️", "pl_leave": "🚪", "pl_radio": "📻",
}
ICONS: dict[str, discord.Emoji | str] = dict(ICON_FALLBACK)
ICONS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "icons")
SEEK_STEP = 15  # секунд — перемотка кнопками ⏪ ⏩
VOLUME_STEP = 0.1


async def sync_icons(bot: commands.Bot):
    """Загрузить значки плеера как эмодзи приложения (один раз; дальше берём уже загруженные)."""
    try:
        have = {e.name: e for e in await bot.fetch_application_emojis()}
        for name in ICON_FALLBACK:
            if name not in have:
                path = os.path.join(ICONS_DIR, f"{name}.png")
                if os.path.exists(path):
                    with open(path, "rb") as f:
                        have[name] = await bot.create_application_emoji(name=name, image=f.read())
            if name in have:
                ICONS[name] = have[name]
    except discord.HTTPException as e:
        log.warning("Значки плеера не загрузились, будут обычные эмодзи: %s", e)


def status_line(st: GuildMusic) -> str:
    t = st.current
    parts = [t.source, f"{len(st.queue)} в очереди"]
    if st.loop != "off":
        parts.append(f"повтор: {LOOP_NAMES[st.loop]}")
    if t.requester:
        parts.append(f"добавил {t.requester.mention}")
    return " • ".join(parts)


class PlayerView(discord.ui.LayoutView):
    """«Сейчас играет» и кнопки — одна карточка: обложка справа, название, длительность, под ней три ряда кнопок.
    Кнопки серые, цветом выделено только важное: включённый повтор, «добавить» и «выйти»."""

    def __init__(self, cog: "Music", st: GuildMusic, paused: bool = False, cover: bool = True):
        super().__init__(timeout=None)
        self.cog, self.st = cog, st
        t = st.current
        head = "На паузе" if paused else ("В эфире" if t.live else "Сейчас играет")
        name = t.name[:250]
        if t.page_url:  # скобки в названии и адресе сломали бы ссылку
            name = name.replace("[", "(").replace("]", ")")
            title = f"[{name}]({t.page_url.replace(')', '%29')})"
        else:
            title = name
        text = f"-# {head}\n### {title}" + (f"\n{t.author}" if t.author and not t.live else "")
        box = discord.ui.Container(accent_colour=discord.Colour.from_rgb(*PANEL_RGB))
        if t.thumbnail and cover:
            box.add_item(discord.ui.Section(text, accessory=discord.ui.Thumbnail(t.thumbnail)))
        else:
            box.add_item(discord.ui.TextDisplay(text))
        if t.live:
            box.add_item(discord.ui.TextDisplay("**Прямой эфир**"))
        else:
            sec = int(st.position())
            pos = f"{sec // 60}:{sec % 60:02d}" if paused else None
            length = fmt_duration(t.duration)
            box.add_item(discord.ui.TextDisplay(f"**Длительность:** {pos + ' / ' if pos else ''}{length}"))
        box.add_item(discord.ui.TextDisplay(f"-# {status_line(st)}"))
        box.add_item(discord.ui.Separator())
        grey, accent = discord.ButtonStyle.secondary, discord.ButtonStyle.primary
        loop_icon = "pl_loop1" if st.loop == "track" else "pl_loop"
        rows = [
            [("pl_shuffle", grey, self.shuffle), ("pl_voldown", grey, self.vol_down),
             (f"{round(st.volume * 100)}%", grey, None), ("pl_volup", grey, self.vol_up),
             (loop_icon, accent if st.loop != "off" else grey, self.cycle_loop)],
            [("pl_back", grey, self.rewind), ("pl_prev", grey, self.previous),
             ("pl_play" if paused else "pl_pause", grey, self.pause_resume), ("pl_next", grey, self.skip),
             ("pl_fwd", grey, self.forward)],
            [("pl_add", discord.ButtonStyle.success, self.add), ("pl_queue", grey, self.show_queue),
             ("pl_star", grey, self.star), ("pl_stop", grey, self.stop_music), ("pl_leave", discord.ButtonStyle.danger,
                                                                          self.leave)],
        ]
        for row in rows:
            bar = discord.ui.ActionRow()
            for key, style, callback in row:
                if callback is None:  # громкость — просто надпись
                    bar.add_item(discord.ui.Button(label=key, style=style, disabled=True))
                    continue
                live_only_off = t.live and callback in (self.rewind, self.forward, self.cycle_loop, self.star)
                btn = discord.ui.Button(emoji=ICONS[key], style=style, disabled=live_only_off)
                btn.callback = callback
                bar.add_item(btn)
            box.add_item(bar)
        self.add_item(box)

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if await perms.deny(interaction, "music"):
            return False
        if same_channel(interaction):
            return True
        await interaction.response.send_message(NOT_WITH_BOT, ephemeral=True, delete_after=30)
        return False

    async def redraw(self, interaction: discord.Interaction):
        if self.st.current is None:
            return await interaction.response.defer()
        vc = interaction.guild.voice_client
        self.st.view = PlayerView(self.cog, self.st, paused=bool(vc and vc.is_paused()))
        await interaction.response.edit_message(view=self.st.view)

    async def shuffle(self, interaction: discord.Interaction):
        items = list(self.st.queue)
        random.shuffle(items)
        self.st.queue = deque(items)
        await self.redraw(interaction)

    async def vol_down(self, interaction: discord.Interaction):
        self.cog.set_volume(interaction.guild, self.st.volume - VOLUME_STEP)
        await self.redraw(interaction)

    async def vol_up(self, interaction: discord.Interaction):
        self.cog.set_volume(interaction.guild, self.st.volume + VOLUME_STEP)
        await self.redraw(interaction)

    async def cycle_loop(self, interaction: discord.Interaction):
        self.st.loop = {"off": "queue", "queue": "track", "track": "off"}[self.st.loop]
        await self.redraw(interaction)

    async def rewind(self, interaction: discord.Interaction):
        await interaction.response.defer()
        self.cog.seek(interaction.guild, -SEEK_STEP)

    async def forward(self, interaction: discord.Interaction):
        await interaction.response.defer()
        self.cog.seek(interaction.guild, SEEK_STEP)

    async def previous(self, interaction: discord.Interaction):
        if not self.st.history:
            return await interaction.response.send_message("Предыдущих треков нет", ephemeral=True, delete_after=15)
        await interaction.response.defer()
        await self.cog.go_back(interaction.guild)

    async def pause_resume(self, interaction: discord.Interaction):
        vc = interaction.guild.voice_client
        if vc.is_paused():
            vc.resume()
            self.st.resumed()
        elif vc.is_playing():
            vc.pause()
            self.st.paused()
        await self.redraw(interaction)

    async def skip(self, interaction: discord.Interaction):
        await interaction.response.defer()
        self.cog.skip_current(interaction.guild)

    async def add(self, interaction: discord.Interaction):
        await interaction.response.send_modal(SongModal(self.cog))

    async def show_queue(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=queue_embed(self.st), ephemeral=True, delete_after=120)

    async def star(self, interaction: discord.Interaction):
        t = self.st.current
        if not t or t.live or not (t.page_url or t.query):
            return await interaction.response.send_message("Эту запись в подборку не добавить", ephemeral=True,
                                                           delete_after=30)
        added = await add_picks(interaction.guild.id, [t], interaction.user.id, owner=interaction.user.id)
        await interaction.response.send_message(f"⭐ **{t.name}** — в твоей подборке (`/picks`)" if added else
                                                "⭐ Эта песня уже в твоей подборке", ephemeral=True, delete_after=30)

    async def stop_music(self, interaction: discord.Interaction):  # не stop: так называется метод самой View
        """Остановить музыку, но остаться в канале — можно сразу включить другое."""
        await interaction.response.defer()
        await self.cog.stop_playing(interaction.guild, f"⏹️ Остановил {interaction.user.mention}")

    async def leave(self, interaction: discord.Interaction):
        await interaction.response.defer()
        await self.cog.stop_all(interaction.guild, f"👋 {interaction.user.mention} отключил бота")


# ---------- подборки: общая (всё, что играло на сервере) и личная у каждого ----------
PICK_KEYS = ("id", "title", "url", "duration", "thumbnail", "author", "added_by")


async def picks(guild_id: int, owner: int = 0) -> list[dict]:
    """owner=0 — общая подборка сервера, иначе — личная подборка участника."""
    rows = await db.fetchall(f"SELECT {', '.join(PICK_KEYS)} FROM song_picks WHERE guild_id=? AND owner_id=? "
                             "ORDER BY id", (guild_id, owner))
    return [dict(zip(PICK_KEYS, r)) for r in rows]


async def add_picks(guild_id: int, tracks: list[Track], user_id: int, owner: int = 0) -> int:
    """Добавить в подборку (без повторов). Возвращает, сколько добавилось."""
    added = 0
    for t in tracks:
        url = t.pick_key or t.page_url or t.query  # у треков из ВК ссылки может не быть — «исполнитель - название»
        if url:  # одним запросом: проверка «уже есть» и вставка не разойдутся при одновременных вызовах
            added += await db.execute_count(
                "INSERT INTO song_picks (guild_id, owner_id, title, url, duration, thumbnail, author, added_by, "
                "created_at) SELECT ?,?,?,?,?,?,?,?,? WHERE NOT EXISTS (SELECT 1 FROM song_picks "
                "WHERE guild_id=? AND owner_id=? AND url=?)",
                (guild_id, owner, t.name, url, t.duration, t.thumbnail, t.author, user_id, int(time.time()),
                 guild_id, owner, url))
    return added


def pick_track(p: dict) -> Track:
    link = p["url"].startswith("http")
    return Track(title=p["title"], page_url=p["url"] if link else None, query=None if link else p["url"],
                 duration=p["duration"], source="⭐ Подборка", author=p["author"], thumbnail=p["thumbnail"],
                 pick_key=p["url"])


def picks_embed(items: list[dict], mine: bool) -> discord.Embed:
    lines = [f"`{i}.` {p['title']} ({fmt_duration(p['duration'])})" for i, p in enumerate(items[-40:][::-1], 1)]
    if len(items) > 40:
        lines.append(f"…и ещё {len(items) - 40}")
    title = f"⭐ Моя подборка — {len(items)}" if mine else f"🎶 Общая подборка сервера — {len(items)}"
    empty = ("Пока пусто — добавь песню ➕ или нажми ⭐ в плеере" if mine
             else "Пока пусто — сюда сами попадают все песни, которые играли на сервере")
    embed = discord.Embed(title=title, colour=COLOUR, description="\n".join(lines) or empty)
    embed.set_footer(text="Сначала новые · ▶️ включает подборку вперемешку · "
                          + ("⭐ в плеере добавляет песню сюда" if mine else "сюда попадает всё, что играло"))
    return embed


class PicksView(discord.ui.View):
    def __init__(self, cog: "Music", mine: bool):
        super().__init__(timeout=300)
        self.cog, self.mine = cog, mine
        self.switch.label = "Общая подборка" if mine else "Моя подборка"
        self.switch.emoji = "🎶" if mine else "⭐"

    def owner(self, interaction: discord.Interaction) -> int:
        return interaction.user.id if self.mine else 0

    @discord.ui.button(label="Включить", emoji="▶️", style=discord.ButtonStyle.success)
    async def play_all(self, interaction: discord.Interaction, _):
        await self.cog.play_picks(interaction, self.owner(interaction))

    @discord.ui.button(label="Добавить", emoji="➕", style=discord.ButtonStyle.secondary)
    async def add(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(AddPickModal(self.owner(interaction)))

    @discord.ui.button(label="Убрать", emoji="🗑️", style=discord.ButtonStyle.secondary)
    async def remove(self, interaction: discord.Interaction, _):
        items = await picks(interaction.guild.id, self.owner(interaction))
        if not self.mine and not interaction.user.guild_permissions.manage_guild:
            items = [p for p in items if p["added_by"] == interaction.user.id]
        if not items:
            return await interaction.response.send_message("Убирать нечего: из общей подборки можно убрать только "
                                                           "свои песни", ephemeral=True, delete_after=30)
        await interaction.response.send_message("🗑️ Что убрать из подборки?",
                                                view=RemovePickView(items[-25:], self.owner(interaction)),
                                                ephemeral=True, delete_after=120)

    @discord.ui.button(label="Моя подборка", emoji="⭐", style=discord.ButtonStyle.primary)
    async def switch(self, interaction: discord.Interaction, _):
        mine = not self.mine
        items = await picks(interaction.guild.id, interaction.user.id if mine else 0)
        await interaction.response.edit_message(embed=picks_embed(items, mine), view=PicksView(self.cog, mine))


class AddPickModal(discord.ui.Modal, title="⭐ Добавить в подборку"):
    query = discord.ui.TextInput(label="Название песни или ссылка (можно плейлист)", max_length=300,
                                 placeholder="Miyagi - Minor  или  ссылка YouTube / SoundCloud / ВК")

    def __init__(self, owner: int):
        super().__init__()
        self.owner = owner

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True, thinking=True)
        try:
            _, tracks = await asyncio.to_thread(resolve, self.query.value.strip())
        except Exception as e:
            return await interaction.followup.send(f"⚠️ {explain(e)}", ephemeral=True)
        if not tracks:
            return await interaction.followup.send("😕 Ничего не нашёл", ephemeral=True)
        added = await add_picks(interaction.guild.id, tracks, interaction.user.id, self.owner)
        text = (f"⭐ Добавил **{tracks[0].name}**" if len(tracks) == 1 else f"⭐ Добавил песен: **{added}**") \
            if added else "⭐ Это уже есть в подборке"
        await interaction.followup.send(text, ephemeral=True)


class RemovePickView(discord.ui.View):
    def __init__(self, items: list[dict], owner: int):
        super().__init__(timeout=120)
        self.owner = owner
        self.pick.options = [discord.SelectOption(label=p["title"][:100], value=str(p["id"])) for p in items]
        self.pick.max_values = len(self.pick.options)

    @discord.ui.select(placeholder="🗑️ Выбери песни", options=[discord.SelectOption(label="-")])
    async def pick(self, interaction: discord.Interaction, select):
        for pid in select.values:
            await db.execute("DELETE FROM song_picks WHERE id=? AND guild_id=? AND owner_id=?",
                             (int(pid), interaction.guild.id, self.owner))
        await interaction.response.edit_message(content=f"🗑️ Убрано из подборки: {len(select.values)}", view=None)


class RadioView(discord.ui.View):
    """Список радиостанций: выбрал — играет сразу, очередь песен очищается."""

    def __init__(self, cog: "Music"):
        super().__init__(timeout=300)
        self.cog = cog
        self.pick.options = [discord.SelectOption(label=name, emoji=emoji, value=str(i))
                             for i, (name, emoji, _) in enumerate(RADIO)]

    @discord.ui.select(placeholder="📻 Выбери радиостанцию", options=[discord.SelectOption(label="-")])
    async def pick(self, interaction: discord.Interaction, select):
        await self.cog.start_radio(interaction, int(select.values[0]))


class SongModal(discord.ui.Modal, title="🎵 Включить музыку"):
    """Кнопка «Музыка» в панели комнаты: название или ссылка, а не помнишь — описание для ИИ."""
    query = discord.ui.TextInput(label="Название песни или ссылка", required=False, max_length=300,
                                 placeholder="Miyagi - Minor  или  ссылка YouTube / SoundCloud / ВК")
    describe = discord.ui.TextInput(label="Не помнишь название? Опиши песню", required=False, max_length=300,
                                    style=discord.TextStyle.paragraph,
                                    placeholder="строчка из песни или «грустная песня из тиктока про дождь»")

    def __init__(self, cog: "Music"):
        super().__init__()
        self.cog = cog

    async def on_submit(self, interaction: discord.Interaction):
        query, describe = self.query.value.strip(), self.describe.value.strip()
        if not query and not describe:
            return await interaction.response.send_message("Напиши название, ссылку или опиши песню 🙂",
                                                           ephemeral=True, delete_after=15)
        await self.cog.request(interaction, query, describe)


class Music(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.states: dict[int, GuildMusic] = {}
        self.tasks: set[asyncio.Task] = set()

    def state(self, guild_id: int) -> GuildMusic:
        return self.states.setdefault(guild_id, GuildMusic())

    # ---------- логика плеера ----------
    async def play_next(self, guild: discord.Guild):
        """Включить следующий трек. Под замком: два одновременных вызова (добавили песню, пока первая ещё
        грузится) иначе оба дошли бы до vc.play, и второй упал бы с «Already playing audio»."""
        st = self.state(guild.id)
        async with st.lock:
            await self._play_next(guild, st)

    async def _play_next(self, guild: discord.Guild, st: GuildMusic):
        vc = guild.voice_client
        while True:
            if vc is None or not vc.is_connected():
                st.current = None
                return await self.close_panel(st, "⏹️ Музыка остановлена")
            if vc.is_playing() or vc.is_paused():
                return  # уже играет — включил параллельный вызов
            if not st.queue:
                st.current = None
                return await self.close_panel(st, "✅ Очередь закончилась. Добавь ещё: `/play`")
            track = st.queue.popleft()
            offset, st.seek_to = st.seek_to, None
            keep_paused, st.seek_paused = st.seek_paused, False
            try:
                if track.needs_refresh():
                    await asyncio.to_thread(track.refresh)
                opts = dict(FFMPEG_OPTS)
                if offset:
                    opts["before_options"] = f"-ss {int(offset)} " + opts["before_options"]
                source = discord.PCMVolumeTransformer(
                    discord.FFmpegPCMAudio(track.stream_url, executable=FFMPEG, **opts), volume=st.volume)
            except Exception as e:
                log.exception("Не удалось запустить трек")
                if st.channel:
                    try:
                        self.remember(st, await st.channel.send(f"⚠️ Пропускаю **{track.name}**: {explain(e)}",
                                                                allowed_mentions=discord.AllowedMentions.none()))
                    except discord.HTTPException:
                        pass
                continue
            break

        st.current = track

        def after(error):
            if error:
                log.error("Ошибка воспроизведения: %s", error)
            asyncio.run_coroutine_threadsafe(self.on_track_end(guild), self.bot.loop)

        vc.play(source, after=after)
        st.playing_from(offset or 0)
        if keep_paused:  # перемотали на паузе — остаёмся на паузе
            vc.pause()
            st.paused()
        if offset is not None and st.panel:  # перемотка — та же песня, карточку правим на месте
            try:
                st.view = PlayerView(self, st, paused=keep_paused)
                await st.panel.edit(view=st.view, allowed_mentions=discord.AllowedMentions.none())
            except discord.HTTPException:
                pass
            return
        await self.send_panel(st)
        if not track.live and (track.page_url or track.query):  # всё, что играло, — в общую подборку сервера
            requester = track.requester.id if track.requester else 0
            task = asyncio.create_task(add_picks(guild.id, [track], requester))
            self.tasks.add(task)
            task.add_done_callback(self.tasks.discard)

    async def on_track_end(self, guild: discord.Guild):
        st = self.state(guild.id)
        finished, reason = st.current, st.manual
        st.manual = None
        if reason == "seek" and finished:
            st.queue.appendleft(finished)
            return await self.play_next(guild)
        st.seek_to, st.seek_paused = None, False
        if finished and reason is None and time.monotonic() - st.started < 2:
            # трек оборвался сразу (поток не открылся) — при повторе трека это был бы бесконечный цикл
            st.fail_streak += 1
            if st.fail_streak >= 3:
                st.fail_streak = 0
                if st.loop == "track":
                    st.loop = "off"
                if st.channel:
                    self.remember(st, await st.channel.send(f"⚠️ **{finished.name}** не играет — пропускаю"))
                return await self.play_next(guild)
        else:
            st.fail_streak = 0
        if finished and reason not in ("stop", "back"):
            if st.loop == "track" and reason != "skip":
                st.queue.appendleft(finished)
            else:
                st.history.append(finished)
                if st.loop == "queue":
                    st.queue.append(finished)
        if reason != "stop":
            await self.play_next(guild)

    def skip_current(self, guild: discord.Guild):
        st, vc = self.state(guild.id), guild.voice_client
        if vc and (vc.is_playing() or vc.is_paused()):
            st.manual = "skip"
            vc.stop()  # after() включит следующий

    async def go_back(self, guild: discord.Guild):
        st, vc = self.state(guild.id), guild.voice_client
        prev = st.history.pop()
        if st.current:
            st.queue.appendleft(st.current)
        st.queue.appendleft(prev)
        if vc and (vc.is_playing() or vc.is_paused()):
            st.manual = "back"
            vc.stop()
        else:
            await self.play_next(guild)

    def seek(self, guild: discord.Guild, delta: int):
        """Перемотать текущий трек на delta секунд: ffmpeg перезапускается с новой позиции."""
        st, vc = self.state(guild.id), guild.voice_client
        t = st.current
        if not t or t.live or not vc or not (vc.is_playing() or vc.is_paused()):
            return
        target = st.position() + delta
        if t.duration and target >= t.duration - 2:
            return self.skip_current(guild)
        st.seek_to = max(0.0, target)  # 0 — тоже перемотка (в начало); None — «новый трек»
        st.seek_paused = vc.is_paused()
        st.manual = "seek"
        vc.stop()

    async def stop_playing(self, guild: discord.Guild, text: str):
        """⏹: очистить очередь и остановить звук, но остаться в канале."""
        st = self.state(guild.id)
        st.queue.clear()
        st.loop = "off"
        st.seek_to, st.seek_paused = None, False
        vc = guild.voice_client
        if vc and (vc.is_playing() or vc.is_paused()):
            st.manual = "stop"  # только если after() точно сработает — иначе флаг остановил бы следующую песню
            vc.stop()
        st.current = None
        await self.close_panel(st, text)

    async def stop_all(self, guild: discord.Guild, text: str = "⏹️ Музыка остановлена"):
        st = self.state(guild.id)
        st.queue.clear()
        st.loop = "off"
        st.seek_to, st.seek_paused = None, False
        st.current = None
        if vc := guild.voice_client:
            if vc.is_playing() or vc.is_paused():
                st.manual = "stop"
                vc.stop()
            await vc.disconnect()
        await self.clear_messages(st)

    def set_volume(self, guild: discord.Guild, value: float):
        st = self.state(guild.id)
        st.volume = round(min(1.5, max(0.1, value)), 2)
        vc = guild.voice_client
        if vc and isinstance(vc.source, discord.PCMVolumeTransformer):
            vc.source.volume = st.volume

    @staticmethod
    def remember(st: GuildMusic, msg):
        """Сообщение о песне — удалим, когда бот уйдёт из канала."""
        if msg is not None:
            st.messages.append((msg.channel.id, msg.id))

    async def clear_messages(self, st: GuildMusic):
        """Бот ушёл: убрать панель и все его сообщения о песнях."""
        if st.panel:
            self.remember(st, st.panel)
            st.panel = None
        items, st.messages = st.messages, []
        for channel_id, message_id in items:
            channel = self.bot.get_channel(channel_id)
            if channel:
                try:
                    await channel.get_partial_message(message_id).delete()
                except discord.HTTPException:
                    pass

    @staticmethod
    def retire(st: GuildMusic):
        """Карточка удалена или закрыта — её кнопки больше не слушаем (иначе каждая песня оставляла бы их в памяти)."""
        if st.view:
            st.view.stop()
            st.view = None

    async def send_panel(self, st: GuildMusic):
        if st.panel:
            try:
                await st.panel.delete()
            except discord.HTTPException:
                pass
            st.panel = None
        self.retire(st)
        if not (st.channel and st.current):
            return
        for cover in (True, False):  # Discord может не принять обложку — тогда карточка без неё
            st.view = PlayerView(self, st, cover=cover)
            try:
                st.panel = await st.channel.send(view=st.view, allowed_mentions=discord.AllowedMentions.none())
                return
            except discord.Forbidden:
                break
            except discord.HTTPException:
                if not cover:
                    break
        log.warning("Музыка: не получилось отправить карточку в #%s", getattr(st.channel, "name", "?"))
        self.retire(st)

    async def close_panel(self, st: GuildMusic, text: str):
        if st.panel:
            done = discord.ui.LayoutView(timeout=None)
            done.add_item(discord.ui.Container(discord.ui.TextDisplay(text),
                                               accent_colour=discord.Colour.from_rgb(*PANEL_RGB)))
            try:
                await st.panel.edit(view=done, allowed_mentions=discord.AllowedMentions.none())
            except discord.HTTPException:
                pass
            self.remember(st, st.panel)
            st.panel = None
        self.retire(st)

    # ---------- команды ----------
    async def check_same(self, interaction: discord.Interaction) -> bool:
        if await perms.deny(interaction, "music"):
            return False
        if same_channel(interaction):
            return True
        await interaction.response.send_message(NOT_WITH_BOT, ephemeral=True)
        return False

    async def precheck(self, interaction: discord.Interaction) -> discord.VoiceChannel | None:
        """Есть доступ, человек в голосовом и бот не занят в другом канале? Возвращает канал человека."""
        if await perms.deny(interaction, "music"):
            return None
        voice = interaction.user.voice
        if not voice or not voice.channel:
            await interaction.response.send_message("Сначала зайди в голосовой канал 🎧", ephemeral=True)
            return None
        st = self.state(interaction.guild.id)
        vc = interaction.guild.voice_client
        if vc and vc.channel != voice.channel and (vc.is_playing() or vc.is_paused() or st.queue):
            await interaction.response.send_message(
                f"🎶 Я уже играю в {vc.channel.mention}. Зайди туда, чтобы добавить трек.", ephemeral=True)
            return None
        return voice.channel

    async def enqueue(self, interaction: discord.Interaction, channel: discord.VoiceChannel,
                      tracks: list[Track], title: str | None, colour_title: str = "📃 Добавлен плейлист"):
        st = self.state(interaction.guild.id)
        vc = interaction.guild.voice_client
        if vc is None:
            vc = await channel.connect(self_deaf=True)
        elif vc.channel != channel:
            await vc.move_to(channel)

        st.channel = channel  # панель — в чате голосового канала
        for t in tracks:
            t.requester = interaction.user
        st.queue.extend(tracks)
        playing = vc.is_playing() or vc.is_paused()

        if tracks[0].live:  # радио — без «добавлено в очередь», сразу в эфир
            await self.reply(interaction, st, f"📻 {interaction.user.mention} включил радио **{tracks[0].name}**")
            return self.skip_current(interaction.guild) if playing else await self.play_next(interaction.guild)
        if len(tracks) == 1 and title is None:
            embed = added_embed(tracks[0], len(st.queue) if playing else 0)
        else:
            preview = "\n".join(f"`{i}.` {t.name}" for i, t in enumerate(tracks[:10], 1))
            if len(tracks) > 10:
                preview += f"\n…и ещё {len(tracks) - 10}"
            embed = discord.Embed(title=f"{colour_title}: {title}", description=preview, colour=COLOUR)
            embed.set_footer(text=f"Треков: {len(tracks)}")
            if tracks[0].thumbnail:
                embed.set_thumbnail(url=tracks[0].thumbnail)
        self.remember(st, await interaction.followup.send(embed=embed))
        await achievements.bump(interaction.user, "tracks")
        if not playing:
            await self.play_next(interaction.guild)
        elif st.current and st.current.live:  # играло радио — переключаемся на песню
            self.skip_current(interaction.guild)

    async def reply(self, interaction: discord.Interaction, st: GuildMusic, text: str):
        """Ответ после defer — тоже удалится, когда бот уйдёт."""
        self.remember(st, await interaction.followup.send(text))

    async def request(self, interaction: discord.Interaction, query: str, describe: str = ""):
        """Найти и включить: название или ссылка, а если не нашлось или есть описание — песню угадывает ИИ."""
        if not (channel := await self.precheck(interaction)):
            return
        await interaction.response.defer(thinking=True)
        st = self.state(interaction.guild.id)
        title, tracks, guessed = None, [], None
        try:
            if query:
                title, tracks = await asyncio.to_thread(resolve, query)
            if not tracks and ai.ready() and not re.match(r"https?://", query):
                guessed = await ai.guess_song(describe or query)
                if guessed:
                    title, tracks = await asyncio.to_thread(resolve, guessed)
        except ai.AIError as e:
            return await self.reply(interaction, st, f"😕 Ничего не нашёл, а ИИ не помог: {e}")
        except Exception as e:
            log.info("Не смог открыть %r: %s", query, e)
            return await self.reply(interaction, st, f"⚠️ {explain(e)}")
        if not tracks:
            return await self.reply(interaction, st, f"😕 Ничего не нашёл по запросу **{query or describe}**")
        if guessed:
            await self.reply(interaction, st, f"🤖 Похоже, это **{guessed}**")
        await self.enqueue(interaction, channel, tracks, title)

    async def start_radio(self, interaction: discord.Interaction, index: int):
        """Включить радиостанцию: очередь песен очищается, радио играет, пока не включат другое."""
        if not (channel := await self.precheck(interaction)):
            return
        name, emoji, url = RADIO[index]
        await interaction.response.defer(thinking=True)
        st = self.state(interaction.guild.id)
        st.queue.clear()
        st.loop = "off"
        track = Track(title=f"{emoji} {name}", page_url=None, duration=None, source="Радио", stream_url=url, live=True)
        await self.enqueue(interaction, channel, [track], None)

    @app_commands.command(name="play", description="Включить песню или плейлист (название, ссылка YouTube/SoundCloud/ВК)")
    @app_commands.describe(query="Название, ссылка на трек/плейлист — или опиши песню, ИИ угадает")
    @app_commands.guild_only()
    async def play(self, interaction: discord.Interaction, query: str):
        await self.request(interaction, query)

    async def show_picks(self, interaction: discord.Interaction, mine: bool = False):
        """Кнопка «Подборка» в панели комнаты и /picks: список и кнопки (общая ↔ моя)."""
        items = await picks(interaction.guild.id, interaction.user.id if mine else 0)
        await interaction.response.send_message(embed=picks_embed(items, mine), view=PicksView(self, mine),
                                                ephemeral=True, delete_after=300)

    async def play_picks(self, interaction: discord.Interaction, owner: int = 0):
        if not (channel := await self.precheck(interaction)):
            return
        items = await picks(interaction.guild.id, owner)
        if not items:
            return await interaction.response.send_message("В подборке пока пусто — добавь песни ➕", ephemeral=True,
                                                           delete_after=30)
        await interaction.response.defer(thinking=True)
        tracks = [pick_track(p) for p in items]
        random.shuffle(tracks)
        await self.enqueue(interaction, channel, tracks[:MAX_PLAYLIST], "моя подборка" if owner else "общая подборка",
                           colour_title="⭐ Включена")

    @app_commands.command(name="picks", description="Подборки песен: общая (всё, что играло) и твоя личная")
    @app_commands.describe(mine="Показать твою личную подборку")
    @app_commands.guild_only()
    async def picks_cmd(self, interaction: discord.Interaction, mine: bool = False):
        if not await perms.deny(interaction, "music"):
            await self.show_picks(interaction, mine)

    @app_commands.command(name="radio", description="Включить радиостанцию")
    @app_commands.describe(station="Радиостанция из списка")
    @app_commands.choices(station=[app_commands.Choice(name=name, value=i) for i, (name, _, _) in enumerate(RADIO)])
    @app_commands.guild_only()
    async def radio(self, interaction: discord.Interaction, station: app_commands.Choice[int]):
        await self.start_radio(interaction, station.value)

    @app_commands.command(name="genre", description="Включить подборку по жанру: фонк, рок, рэп…")
    @app_commands.describe(genre="Жанр — выбери из списка или впиши свой", count="Сколько треков (5-50)")
    @app_commands.guild_only()
    async def genre(self, interaction: discord.Interaction, genre: str,
                    count: app_commands.Range[int, 5, 50] = 15):
        if not (channel := await self.precheck(interaction)):
            return
        await interaction.response.defer(thinking=True)
        try:
            tracks = await asyncio.to_thread(search_genre, genre, count)
        except Exception as e:
            note_yt_error(e)
            return await self.reply(interaction, self.state(interaction.guild.id), f"⚠️ {explain(e)}")
        if not tracks:
            return await self.reply(interaction, self.state(interaction.guild.id), f"😕 Не нашёл треков в жанре **{genre}**")
        await self.enqueue(interaction, channel, tracks, genre, colour_title="🎧 Подборка")

    @genre.autocomplete("genre")
    async def genre_autocomplete(self, interaction: discord.Interaction, current: str):
        current = current.lower()
        return [app_commands.Choice(name=g, value=g) for g in GENRES if current in g.lower()][:25]

    @app_commands.command(name="skip", description="Пропустить трек")
    @app_commands.guild_only()
    async def skip(self, interaction: discord.Interaction):
        if await self.check_same(interaction):
            self.skip_current(interaction.guild)
            await interaction.response.send_message("⏭️ Пропущено", delete_after=30)

    @app_commands.command(name="stop", description="Остановить музыку и выйти из канала")
    @app_commands.guild_only()
    async def stop(self, interaction: discord.Interaction):
        if await self.check_same(interaction):
            await self.stop_all(interaction.guild, f"⏹️ Остановил {interaction.user.mention}")
            await interaction.response.send_message("⏹️ Остановлено", delete_after=30)

    @app_commands.command(name="pause", description="Пауза / продолжить")
    @app_commands.guild_only()
    async def pause(self, interaction: discord.Interaction):
        if await self.check_same(interaction):
            vc = interaction.guild.voice_client
            st = self.state(interaction.guild.id)
            if vc.is_paused():
                vc.resume()
                st.resumed()
                await interaction.response.send_message("▶️ Продолжаем", delete_after=30)
            else:
                vc.pause()
                st.paused()
                await interaction.response.send_message("⏸️ Пауза", delete_after=30)

    @app_commands.command(name="queue", description="Показать очередь")
    @app_commands.guild_only()
    async def queue(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=queue_embed(self.state(interaction.guild.id)), ephemeral=True)

    @app_commands.command(name="volume", description="Громкость 10-150%")
    @app_commands.guild_only()
    async def volume(self, interaction: discord.Interaction, percent: app_commands.Range[int, 10, 150]):
        if await self.check_same(interaction):
            self.set_volume(interaction.guild, percent / 100)
            await interaction.response.send_message(f"🔊 Громкость {percent}%", delete_after=30)

    @commands.Cog.listener()
    async def on_ready(self):
        if ICONS["pl_play"] == ICON_FALLBACK["pl_play"]:
            await sync_icons(self.bot)

    @commands.Cog.listener()
    async def on_voice_state_update(self, member, before, after):
        if member.id == self.bot.user.id and before.channel and after.channel is None:
            # бота отключили (выгнали из канала и т.п.) — убираем его сообщения о песнях
            st = self.state(member.guild.id)
            st.queue.clear()
            st.current = None
            return await self.clear_messages(st)
        # Если в канале с ботом никого не осталось — ждём минуту и выходим
        vc = member.guild.voice_client
        if not vc or not vc.channel or before.channel != vc.channel:
            return
        if any(not m.bot for m in vc.channel.members):
            return
        await asyncio.sleep(60)
        if vc.is_connected() and not any(not m.bot for m in vc.channel.members):
            await self.stop_all(member.guild, "👋 Все ушли — я тоже")


async def setup(bot: commands.Bot):
    await bot.add_cog(Music(bot))
