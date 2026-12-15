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


def test_import_from_screenshot_adds_updates_reopens_and_skips():
    """Скриншот «Списка контрактов»: новые — в список, известные — обновить, теневые — вернуть, занятые — не трогать."""
    async def go():
        await db.init(":memory:")
        old = await ct.create(1, "Поручение «Опорный Рубеж?", 229, 23000, 130, 0, 5)  # набран с телефона
        gone = await ct.create(1, "Миссия «Гибкий Предел»", 265, 26500, 130, 60, 5)
        await ct.to_shadow(await ct.get(gone))
        busy = await ct.create(1, "Операция «Северный Баланс»", 258, 26000, 120, 0, 5)
        await ct.move(busy, "open", status="gathering", leader_id=5)

        class Cog:
            refreshed = 0

            async def refresh_panel(self, guild):
                Cog.refreshed += 1

        found = [
            {"name": "Поручение «Опорный Рубеж»", "bills": "281", "reward": "28 000", "duration": "",
             "ttl": "24 ч. 55 мин.", "state": "free"},
            {"name": "Миссия «Гибкий Предел»", "bills": "265", "reward": "26 500 $", "duration": "2 ч. 10 мин.",
             "ttl": "45 ч. 13 мин.", "state": "free"},
            {"name": "Операция «Северный Баланс»", "bills": "258", "reward": "26000", "duration": "2 ч.",
             "ttl": "", "state": "free"},
            {"name": "Экспедиция «Бирюзовый Фарватер»", "bills": "206", "reward": "20 500 $",
             "duration": "1 ч. 30 мин.", "ttl": "24 ч. 55 мин.", "state": "free"},
            {"name": "Проект «Стальной Рубеж»", "bills": "301", "reward": "30 000 $", "duration": "",
             "ttl": "20 ч. 34 мин.", "state": "done"},
        ]
        guild = type("G", (), {"id": 1})()
        text = await ct.Contracts.import_contracts(Cog(), guild, 7, found)
        assert "Добавил (1)" in text and "Обновил (1)" in text and "Вернул из теневого списка (1)" in text
        assert "Уже взяты у нас (1)" in text and "выполнены (1)" in text and Cog.refreshed == 1
        c = await ct.get(old)
        assert (c["bills"], c["reward"], c["duration"], c["ttl"]) == (281, 28000, 130, 1495)  # время работы осталось
        assert (await ct.get(gone))["status"] == "open"
        assert (await ct.get(busy))["status"] == "gathering"
        new = [x for x in await ct.listing(1, ("open",)) if "Бирюзовый" in x["name"]][0]
        assert (new["bills"], new["reward"], new["duration"]) == (206, 20500, 90)
        assert not [x for x in await ct.listing(1, ("open", "shadow")) if "Стальной" in x["name"]]
        await db._conn.close()
    run(go())


def test_crew_from_game_card_fills_shares_and_starts():
    """Скриншот карточки с составом: люди из игры → участники с векселями по игре, контракт начинается."""
    from types import SimpleNamespace as NS

    async def go():
        await db.init(":memory:")
        cid = await ct.create(1, "Поручение «Опорный Рубеж»", 68, 7000, 130, 0, 5)
        await ct.set_member(cid, 99, 10)  # кто-то вписал руками не то — игра главнее

        class Channel:
            async def send(self, **kw):
                return NS(id=500)

        class Cog:
            started = []

            async def channel(self, guild):
                return Channel()

            async def start(self, guild, c):
                Cog.started.append(c["status"])
                await ct.move(c["id"], "gathering", status="active")

            async def redraw(self, guild, c):
                pass

        people = [NS(id=1, bot=False, display_name="Michael Melchonez", name="michael", global_name=None),
                  NS(id=2, bot=False, display_name="Kaisyak", name="kai", global_name="Kaisyak N")]
        guild = NS(id=1, members=people)
        item = {"name": "Поручение «Опорный Рубеж»", "bills": "68", "reward": "7000", "duration": "2 ч. 10 мин.",
                "state": "free", "crew": [{"name": "Kaisyak Nevpisanez", "bills": "30"},
                                          {"name": "Michael Melchonez", "bills": "38"},
                                          {"name": "Glory Redwood", "bills": "5"}]}
        orig = ct.in_family
        ct.in_family = lambda m: True
        try:
            text = await ct.Contracts.crew_from_game(Cog(), guild, 7, item)
        finally:
            ct.in_family = orig
        assert await ct.members(cid) == {2: 30, 1: 38}
        c = await ct.get(cid)
        assert c["status"] == "active" and c["leader_id"] == 7 and c["msg_id"] == 500 and Cog.started == ["gathering"]
        assert "<@1> 38" in text and "Glory Redwood" in text
        await db._conn.close()
    run(go())
