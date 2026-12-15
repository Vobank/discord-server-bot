from types import SimpleNamespace as NS

from cogs.cinema_host import is_host


def member(uid, roles=(), admin=False, manage=False):
    return NS(id=uid, roles=[NS(name=n, id=i) for i, n in roles],
              guild_permissions=NS(administrator=admin, manage_channels=manage))


def test_hosts_by_role_name_role_id_user_id_and_admin():
    keys = {"Ведущий", "555", "42"}
    assert is_host(member(1, [(10, "Ведущий")]), keys)
    assert is_host(member(2, [(555, "Демка")]), keys)
    assert is_host(member(42), keys)
    assert is_host(member(3, admin=True), keys)
    assert is_host(member(4, manage=True), keys)
    assert not is_host(member(5, [(11, "Зритель")]), keys)
    assert not is_host(member(6), set())


def test_whoever_streams_in_the_hall_is_a_host():
    import config
    hall_ch, other = NS(name=config.VC_CINEMA), NS(name="🎮・Игровая")
    streamer = member(9)
    streamer.voice = NS(self_stream=True, channel=hall_ch)
    assert is_host(streamer, set())
    streamer.voice = NS(self_stream=False, channel=hall_ch)  # выключил демку — снова зритель
    assert not is_host(streamer, set())
    streamer.voice = NS(self_stream=True, channel=other)  # стримит в другой комнате — не ведущий зала
    assert not is_host(streamer, set())


def test_floor_given_by_remote_survives_restart_and_is_taken_back():
    import asyncio

    import db
    from cogs.cinema_host import CinemaHost

    class Ow:
        def __init__(self):
            self.speak = None

        def is_empty(self):
            return self.speak is None

    class Channel:
        def __init__(self):
            self.guild = NS(id=1)
            self.perms = {}

        def overwrites_for(self, who):
            ow = Ow()
            ow.speak = self.perms.get(who.id)
            return ow

        async def set_permissions(self, who, overwrite=None, reason=None):
            if overwrite is None:
                self.perms.pop(who.id, None)
            else:
                self.perms[who.id] = overwrite.speak

    async def go():
        await db.init(":memory:")
        ch, viewer, admin_set = Channel(), NS(id=7), NS(id=8)
        ch.perms[8] = True  # администрация дала слово вручную — пульт это не трогает
        first = CinemaHost.__new__(CinemaHost)
        first.granted = {}
        await first.set_floor(ch, viewer, True)
        await first.set_floor(ch, admin_set, True)
        assert ch.perms == {7: True, 8: True}
        restarted = CinemaHost.__new__(CinemaHost)  # бот перезапустился — память пустая, база осталась
        restarted.granted = {}
        await restarted.set_floor(ch, viewer, False)
        await restarted.set_floor(ch, admin_set, False)
        assert ch.perms == {8: True}
        await db._conn.close()

    asyncio.run(go())
