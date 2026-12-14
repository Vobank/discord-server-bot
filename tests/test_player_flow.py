"""Логика плеера без Discord: фальшивый голосовой клиент, ffmpeg не запускается."""
import asyncio
from types import SimpleNamespace as NS

import discord
import pytest

from cogs import music


class FakeVC:
    def __init__(self):
        self.playing = self.paused_ = False
        self.played = []          # (track stream, before_options)
        self.after = None

    def is_connected(self): return True
    def is_playing(self): return self.playing
    def is_paused(self): return self.paused_
    def pause(self): self.playing, self.paused_ = False, True
    def resume(self): self.playing, self.paused_ = True, False

    def play(self, source, after):
        assert not self.playing, "Already playing audio"
        self.playing, self.after = True, after
        self.played.append(source)

    def stop(self):  # как в discord.py: after() вызывается, только если что-то играло
        if self.playing or self.paused_:
            self.playing = self.paused_ = False
            self.ended = True


@pytest.fixture
def env(monkeypatch):
    monkeypatch.setattr(discord, "FFmpegPCMAudio", lambda url, executable=None, **o: (url, o["before_options"]))
    monkeypatch.setattr(discord, "PCMVolumeTransformer", lambda src, volume: src)

    async def no_picks(*a, **k): return 0
    monkeypatch.setattr(music, "add_picks", no_picks)
    vc = FakeVC()
    guild = NS(id=1, voice_client=vc)
    cog = music.Music(NS(loop=None))
    return cog, guild, vc


def track(name):
    return music.Track(title=name, page_url=f"https://x/{name}", duration=200, source="test",
                       stream_url=f"stream:{name}")


async def natural_end(cog, guild, vc):
    vc.playing = vc.paused_ = False
    await cog.on_track_end(guild)


def test_queue_advances_and_history(env):
    cog, guild, vc = env

    async def go():
        st = cog.state(1)
        st.queue.extend([track("A"), track("B")])
        await cog.play_next(guild)
        assert st.current.title == "A"
        st.started -= 10  # отыграл 10 секунд — обычный конец
        await natural_end(cog, guild, vc)
        assert st.current.title == "B" and [t.title for t in st.history] == ["A"]
    asyncio.run(go())


def test_stop_while_idle_does_not_block_next_song(env):
    cog, guild, vc = env

    async def go():
        st = cog.state(1)
        await cog.stop_playing(guild, "стоп")       # ничего не играло
        assert st.manual is None
        st.queue.extend([track("A"), track("B")])
        await cog.play_next(guild)
        st.started -= 10
        await natural_end(cog, guild, vc)
        assert st.current.title == "B"
    asyncio.run(go())


def test_seek_restarts_same_track_with_offset_and_keeps_pause(env):
    cog, guild, vc = env

    async def go():
        st = cog.state(1)
        st.queue.append(track("A"))
        await cog.play_next(guild)
        st.started -= 30
        vc.pause()
        st.paused()
        cog.seek(guild, 15)
        assert st.manual == "seek"
        await cog.on_track_end(guild)
        assert st.current.title == "A"
        assert vc.played[-1][1].startswith("-ss 45 ")
        assert vc.is_paused() and 44 <= st.position() <= 46
        cog.seek(guild, -100)                          # дальше начала — в начало, без -ss
        await cog.on_track_end(guild)
        assert not vc.played[-1][1].startswith("-ss")
    asyncio.run(go())


def test_parallel_play_next_plays_once(env):
    cog, guild, vc = env

    async def go():
        st = cog.state(1)
        st.queue.extend([track("A"), track("B")])
        await asyncio.gather(cog.play_next(guild), cog.play_next(guild))
        assert len(vc.played) == 1 and st.current.title == "A" and len(st.queue) == 1
    asyncio.run(go())


def test_broken_stream_on_track_loop_breaks_out(env):
    cog, guild, vc = env

    async def go():
        st = cog.state(1)
        st.loop = "track"
        st.queue.extend([track("BAD"), track("OK")])
        await cog.play_next(guild)
        for _ in range(3):                             # обрывается сразу, раз за разом
            await natural_end(cog, guild, vc)
        assert st.current.title == "OK" and st.loop == "off"
    asyncio.run(go())
