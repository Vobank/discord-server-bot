"""Музыка ВК через API. Нужен VK_TOKEN в .env (как получить — в README).
Плейлисты, треки, музыка пользователя и поиск. Если ВК отдаёт прямую ссылку на звук (mp3/m3u8) — играем её,
иначе трек ищется по названию на YouTube/SoundCloud."""
import os
import re

import requests

API = "https://api.vk.com/method/"
# Доступ к музыке в API ВК есть только у токенов Kate Mobile, поэтому представляемся ею
UA = "KateMobileAndroid/56 lite-460 (Android 4.4.2; SDK 19; x86; unknown Android SDK built for x86; en)"

VK_URL_RE = re.compile(r"(?:^|//|\.)vk\.(?:com|ru)/", re.I)
PLAYLIST_RE = re.compile(r"(?:playlist|album|audio_playlist)/?(-?\d+)_(\d+)(?:(?:_|/|%2F)([0-9a-f]+))?", re.I)
TRACK_RE = re.compile(r"vk\.(?:com|ru)/audio(-?\d+)_(\d+)", re.I)
AUDIOS_RE = re.compile(r"vk\.(?:com|ru)/audios(-?\d+)", re.I)


class VKError(Exception):
    pass


def is_vk(url: str) -> bool:
    """Ссылка на музыку ВК (плейлист, альбом, трек, аудиозаписи). Видео ВК открывает yt-dlp."""
    return bool(VK_URL_RE.search(url)) and any(r.search(url) for r in (PLAYLIST_RE, TRACK_RE, AUDIOS_RE))


def _call(method: str, **params):
    token = os.getenv("VK_TOKEN")
    if not token:
        raise VKError("Для ссылок ВК нужен VK_TOKEN в файле .env (инструкция в README)")
    try:  # токен — в теле запроса: текст ошибки requests содержит адрес, и токен попал бы в журнал и чат
        resp = requests.post(API + method, data={**params, "access_token": token, "v": "5.131"},
                             headers={"User-Agent": UA}, timeout=15)
        data = resp.json()
    except (requests.RequestException, ValueError):
        raise VKError("ВКонтакте сейчас не отвечает — попробуй позже") from None
    if "error" in data:
        err = data["error"]
        if err.get("error_code") == 5:
            raise VKError("токен ВК недействителен или устарел — получите новый VK_TOKEN (инструкция в README)")
        raise VKError(err.get("error_msg", "ошибка ВК"))
    return data["response"]


def ready() -> bool:
    return bool(os.getenv("VK_TOKEN"))


def stream_of(a: dict) -> str | None:
    """Прямая ссылка на звук или None (ВК прячет её у треков, недоступных через API)."""
    url = a.get("url") or ""
    return url if url.startswith("http") and "audio_api_unavailable" not in url else None


def to_item(a: dict) -> dict:
    thumb = (a.get("album") or {}).get("thumb") or {}
    return {
        "artist": a.get("artist") or "",
        "title": a.get("title") or "",
        "duration": a.get("duration"),
        "cover": thumb.get("photo_600") or thumb.get("photo_300"),
        "id": f"{a.get('owner_id')}_{a.get('id')}" + (f"_{a['access_key']}" if a.get("access_key") else ""),
        "url": stream_of(a),
    }


def search(query: str, count: int = 1) -> list[dict]:
    """Поиск по музыке ВК: [{artist, title, duration, cover, id, url}]."""
    items = _call("audio.search", q=query, count=count, auto_complete=1, sort=2)["items"]
    return [to_item(a) for a in items]


def fresh_url(audio_id: str) -> str | None:
    """Ссылки ВК на звук протухают — получить свежую по id «владелец_трек[_ключ]»."""
    items = _call("audio.getById", audios=audio_id)
    return stream_of(items[0]) if items else None


def get_tracks(url: str, limit: int = 100) -> tuple[str | None, list[dict]]:
    """Возвращает (название плейлиста или None, [{artist, title, duration, cover, id, url}])."""
    name = None
    if m := PLAYLIST_RE.search(url):
        owner, pid, key = m.groups()
        extra = {"access_key": key} if key else {}
        items = _call("audio.get", owner_id=owner, album_id=pid, count=limit, **extra)["items"]
        try:
            name = _call("audio.getPlaylistById", owner_id=owner, playlist_id=pid, **extra).get("title")
        except VKError:
            name = "Плейлист ВК"
    elif m := TRACK_RE.search(url):
        items = _call("audio.getById", audios=f"{m[1]}_{m[2]}")
    elif m := AUDIOS_RE.search(url):
        items = _call("audio.get", owner_id=m[1], count=limit)["items"]
        name = "Музыка пользователя ВК"
    else:
        raise VKError("Не понял ссылку ВК. Нужна ссылка на плейлист, альбом или трек")

    return name, [to_item(a) for a in items]
