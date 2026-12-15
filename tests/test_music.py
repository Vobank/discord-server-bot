import yt_dlp

import vk_music
from cogs import music


def test_explain_bot_check_is_human_readable():
    e = yt_dlp.utils.DownloadError("ERROR: [youtube] DqlIYQf85LM: Sign in to confirm you're not a bot. Use --cookies")
    text = music.explain(e)
    assert "YouTube" in text and "--cookies" not in text
    assert music.explain(vk_music.VKError("нет доступа")).startswith("ВК:")
    assert music.explain(RuntimeError("ERROR: boom\nstack")) == "Не получилось: boom"


def test_search_order_moves_blocked_youtube_last(monkeypatch):
    monkeypatch.setattr(vk_music, "ready", lambda: True)
    monkeypatch.setattr(music, "_yt_blocked_until", 0.0)
    assert [n for n, _ in music.search_order()] == ["YouTube", "ВКонтакте", "SoundCloud"]
    music.note_yt_error(yt_dlp.utils.DownloadError("Sign in to confirm you're not a bot"))
    assert [n for n, _ in music.search_order()] == ["ВКонтакте", "SoundCloud", "YouTube"]
    monkeypatch.setattr(vk_music, "ready", lambda: False)
    assert [n for n, _ in music.search_order()] == ["SoundCloud", "YouTube"]


def test_vk_item_with_and_without_stream():
    a = {"artist": "Alex G", "title": "Not Anywhere", "duration": 124, "owner_id": -2001, "id": 55,
         "url": "https://cs1.vkuseraudio.net/a.mp3", "album": {"thumb": {"photo_600": "https://img/600.jpg"}}}
    item = vk_music.to_item(a)
    assert item["id"] == "-2001_55" and item["url"].endswith(".mp3") and item["cover"].endswith("600.jpg")
    t = music.vk_track(item)
    assert t.stream_url and t.vk_id == "-2001_55" and t.query == "Alex G - Not Anywhere"
    hidden = vk_music.to_item({**a, "url": "https://vk.com/mp3/audio_api_unavailable.mp3", "access_key": "k"})
    assert hidden["url"] is None and hidden["id"] == "-2001_55_k"


def test_track_position_tracks_pause():
    st = music.GuildMusic()
    st.playing_from(30)
    st.started -= 10
    assert 39.5 < st.position() < 41
    st.paused()
    st.paused_at = st.started + 12
    assert 41.5 < st.position() < 42.5


def test_search_skips_drm_soundcloud_and_hidden_vk_tracks(monkeypatch):
    import contextlib

    class FakeYDL:
        def __init__(self, opts):
            self.opts = opts

        def extract_info(self, target, download=False):
            if target.startswith("ytsearch"):
                raise yt_dlp.utils.DownloadError("Sign in to confirm you're not a bot")
            assert self.opts.get("ignoreerrors"), "SoundCloud ищем без падения на DRM"
            return {"entries": [None, {"title": "Song", "webpage_url": "https://soundcloud.com/a/song",
                                       "url": "https://cdn/song.mp3", "formats": [{}]}]}

    @contextlib.contextmanager
    def fake_dl(opts):
        yield FakeYDL(opts)

    monkeypatch.setattr(music, "youtube_dl", fake_dl)
    monkeypatch.setattr(music, "_yt_blocked_until", 0.0)
    monkeypatch.setattr(vk_music, "ready", lambda: True)
    monkeypatch.setattr(vk_music, "search", lambda q, count=1: [
        {"artist": "A", "title": "Hidden", "duration": 1, "cover": None, "id": "1_1", "url": None}])
    _, tracks = music.resolve("song")
    assert [t.title for t in tracks] == ["Song"]          # скрытый трек ВК пропущен, DRM на SoundCloud тоже
    monkeypatch.setattr(vk_music, "search", lambda q, count=1: [
        {"artist": "A", "title": "Hidden", "duration": 1, "cover": None, "id": "1_1", "url": None},
        {"artist": "B", "title": "Open", "duration": 2, "cover": None, "id": "1_2", "url": "https://vk/a.mp3"}])
    _, tracks = music.resolve("song")
    assert tracks[0].stream_url == "https://vk/a.mp3"   # из ВК — первый, который можно проиграть


def test_song_query_adds_artist_from_topic_channel():
    assert music.song_query("Ева", "Combo Soul - Topic") == "Combo Soul - Ева"
    assert music.song_query("Combo Soul - Ева (Official Video)", "ComboSoulVEVO") == "Combo Soul - Ева (Official Video)"
    assert music.song_query("Ева", None) == "Ева"


def test_same_song_rejects_other_song_with_same_title():
    assert music.same_song("Combo Soul - Ева", "Combo Soul - Ева (Official Audio)")
    assert music.same_song("Combo Soul - Ева", "Ева - Combo Soul")
    assert not music.same_song("Combo Soul - Ева", "caramellika - Винтаж - Ева")


def test_blocked_youtube_link_never_plays_other_song(monkeypatch):
    """Ссылка YouTube, который не пустил: ищем «исполнитель - название», чужую «Еву» не ставим."""
    import contextlib

    class FakeYDL:
        def __init__(self, opts):
            self.opts = opts

        def extract_info(self, target, download=False):
            if target.startswith("http") or target.startswith("ytsearch"):
                raise yt_dlp.utils.DownloadError("Sign in to confirm you're not a bot")
            return {"entries": [{"title": "Винтаж - Ева", "uploader": "caramellika",
                                 "webpage_url": "https://soundcloud.com/c/eva", "url": "https://cdn/eva.mp3"}]}

    @contextlib.contextmanager
    def fake_dl(opts):
        yield FakeYDL(opts)

    monkeypatch.setattr(music, "youtube_dl", fake_dl)
    monkeypatch.setattr(music, "_yt_blocked_until", 0.0)
    monkeypatch.setattr(vk_music, "ready", lambda: False)
    monkeypatch.setattr(music, "youtube_title", lambda url: "Combo Soul - Ева")
    try:
        music.resolve("https://youtu.be/DqllYQf85LM")
        raise AssertionError("должна быть понятная ошибка, а не чужая песня")
    except music.NotFoundElsewhere as e:
        assert "Combo Soul" in music.explain(e)
