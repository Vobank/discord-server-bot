import asyncio

import db
from cogs import contracts as ct


def run(coro):
    return asyncio.run(coro)


def test_lifecycle_open_shadow_reopen_and_members():
    async def go():
        await db.init(":memory:")
        cid = await ct.create(1, "Полярный взлёт", 87, 8500, 60, 120, 5)
        c = await ct.get(cid)
        assert c["status"] == "open" and c["expires_at"] > c["created_at"]
        await ct.set_member(cid, 5, 45)
        await ct.set_member(cid, 6, 40)
        await ct.set_member(cid, 6, 42)  # поправил свою долю — не дубль
        assert await ct.members(cid) == {5: 45, 6: 42}
        # второй такой же контракт уходит в теневой — в теневом остаётся одна запись с этим названием
        cid2 = await ct.create(1, "Полярный взлёт", 87, 8500, 60, 120, 5)
        await ct.to_shadow(await ct.get(cid))
        await ct.to_shadow(await ct.get(cid2))
        shadow = await ct.listing(1, ("shadow",))
        assert [s["id"] for s in shadow] == [cid2]
        assert await ct.members(cid) == {}
        await ct.reopen(shadow[0])
        again = await ct.get(cid2)
        assert again["status"] == "open" and again["expires_at"]
        assert await ct.listing(2, ("open",)) == []  # другие серверы не видят
        await db._conn.close()
    run(go())


def test_transitions_are_first_come_first_served():
    async def go():
        await db.init(":memory:")
        cid = await ct.create(1, "Груз", 10, 1000, 0, 0, 5)
        first = await ct.move(cid, "open", status="gathering", leader_id=5)
        second = await ct.move(cid, "open", status="gathering", leader_id=6)
        assert first and not second and (await ct.get(cid))["leader_id"] == 5
        # таймер увёл в теневой, а кнопка «Отменить» уже опоздала
        assert await ct.to_shadow(await ct.get(cid), "gathering")
        assert not await ct.move(cid, "gathering", status="open")
        assert not await ct.to_shadow(await ct.get(cid), "gathering")
        await db._conn.close()
    run(go())
