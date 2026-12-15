"""🎯 Контракты семьи — как в GTA: контракт висит в списке, его берут, собирают состав, выполняют.

Жизнь контракта (таблица contracts, состав — contract_members):
  open      — висит в списке. Если у него есть срок («висит N мин»), по истечении сам уходит в теневой список.
  gathering — кто-то взял: идёт сбор состава (по умолчанию 10 мин), бот зовёт всех с ролью семьи.
              Каждый жмёт «✋ Иду» и сам пишет, сколько векселей берёт → бот считает, сколько $ он получит.
              Взявший может начать раньше («▶ Начать») или добавить людей сам — только из семьи.
              Никто не присоединился — второй круг оповещения; снова никого — контракт уходит в теневой список.
  active    — контракт идёт: таймер длительности, видно состав. По концу таймера бот напоминает отметить итог.
  done / failed — итог. Выполненные попадают в недельный отчёт: векселя, $ и сколько скинуть в казну.
  shadow    — теневой список: снятые и истёкшие контракты. Вернуть в список — одной кнопкой, со старыми
              векселями/наградой/таймерами (поэтому одинаковые контракты не нужно каждый раз вбивать заново).

Скриншот «Списка контрактов» из игры, присланный в канал контрактов, бот читает сам (ИИ, ai.read_contracts):
новые контракты добавляет, у известных обновляет условия и срок, теневые возвращает — вручную вбивать не нужно.
Скриншот карточки контракта с назначенными людьми (справа: «Michael Melchonez — 38 векселей») — это состав:
бот узнаёт людей среди семьи в Discord, записывает каждому его векселя по расчёту игры и начинает контракт.

Настройки — в программе (раздел «Функции» → «Семья» и «Каналы»): время сбора, круги, процент в казну, день отчёта.
"""
import asyncio
import datetime
import logging
import re
import time

import discord
from discord import app_commands
from discord.ext import commands, tasks

import ai
import config
import db
from cogs.garage import COLOUR, channel_for, in_family

log = logging.getLogger(__name__)

STATUS_LIVE = ("open", "gathering", "active")
CFG = config.S["family"].get("contracts") or {}


def cfg(key: str, default):
    return CFG.get(key, default)


# ---------- чистая логика (покрыта тестами) ----------
AMOUNT_RE = re.compile(r"(\d+)(?:[.,](\d+))?([кk]?)")


def parse_amount(text: str | None) -> int:
    """«45», «8 500$», «8.500», «8к», «1.5к» → число. Пусто или мусор → 0."""
    if not text:
        return 0
    m = AMOUNT_RE.fullmatch(re.sub(r"[\s$]", "", text.lower()))
    if not m or not (m[1] + (m[2] or "")).isascii():
        return 0
    whole, frac, k = m[1], m[2] or "", m[3]
    if k:  # «1.5к» = 1500
        return int(float(f"{whole}.{frac or 0}") * 1000)
    if frac and len(frac) == 3:  # «8.500» — разделитель тысяч
        return int(whole + frac)
    return int(whole)


ROUND_TO = 500  # игра округляет долю до 500$: 48 векс. из 229 при награде 23 000$ — это 5 000$, а не 4 820$


def round_like_game(amount: float, reward: int) -> int:
    """До ближайших 500$, как в игре. Маленькие награды (меньше 5 000$) не округляем — там 500$ это много."""
    if reward < ROUND_TO * 10:
        return int(amount)
    return int(amount / ROUND_TO + 0.5) * ROUND_TO


def payouts(reward: int, total_bills: int, shares: dict[int, int]) -> dict[int, int]:
    """Сколько $ получит каждый: награда делится пропорционально векселям и округляется, как в игре.
    База — векселя контракта или сумма долей, если люди взяли больше заявленного (или векселя не указаны).
    Без векселей у всех — поровну."""
    if not shares or reward <= 0:
        return {uid: 0 for uid in shares}
    total = sum(shares.values())
    if total <= 0:
        each = reward // len(shares)
        return {uid: each for uid in shares}
    base = max(total_bills, total)
    return {uid: round_like_game(reward * b / base, reward) for uid, b in shares.items()}


DURATION_RE = re.compile(r"(?:(\d+(?:[.,]\d+)?)\s*(?:ч|час\w*|h)\.?)?\s*(?:(\d+)\s*(?:м|мин\w*|m)?\.?)?")


def parse_minutes(text: str | None) -> int | None:
    """Время контракта как в игре: «2 ч 10 мин», «2ч10м», «2:10», «2 ч», «1.5 ч», «130» (минуты).
    Пусто → 0 (без таймера). Непонятно → None, чтобы переспросить, а не тихо поставить ноль."""
    text = (text or "").strip().lower().replace("ё", "е")
    if not text:
        return 0
    if m := re.fullmatch(r"(\d+)\s*:\s*(\d{1,2})", text):
        return int(m[1]) * 60 + int(m[2])
    m = DURATION_RE.fullmatch(text)
    if not m or not (m[1] or m[2]):
        return None
    return int(float((m[1] or "0").replace(",", ".")) * 60) + int(m[2] or 0)


def fmt_minutes(minutes: int) -> str:
    """130 → «2 ч 10 мин», 120 → «2 ч», 45 → «45 мин» — как показывает игра."""
    h, m = divmod(max(0, int(minutes)), 60)
    return " ".join(filter(None, (f"{h} ч" if h else "", f"{m} мин" if m or not h else "")))


def left(until: int, now: int | None = None) -> str:
    """Сколько осталось до момента until: «8 ч 19 мин», «меньше минуты»."""
    secs = until - int(time.time() if now is None else now)
    return "меньше минуты" if secs < 60 else fmt_minutes(secs // 60)


def when(until: int) -> str:
    """«8 ч 19 мин (до 03:12:45)» — часы показывают время каждого в его часовом поясе, с секундами."""
    return f"{left(until)} (до <t:{until}:T>)"


QUOTES = (("<<", "«"), (">>>", "»"), (">>", "»"), ("„", "«"), ("“", "»"))


def clean_name(name: str) -> str:
    """Названия набирают с телефона: «Миссия <<Стальной Рубеж?» → «Миссия «Стальной Рубеж»»."""
    name = re.sub(r"\s+", " ", name).strip()
    for a, b in QUOTES:
        name = name.replace(a, b)
    if name.count("«") > name.count("»"):
        name = (name[:-1] if name.endswith("?") else name) + "»"
    return name


def name_key(name: str) -> str:
    """Для сравнения названий: без кавычек, регистра и «ё»."""
    return " ".join(re.findall(r"\w+", clean_name(name).lower().replace("ё", "е")))


def plan_import(found: list[dict], existing: list[dict]) -> list[tuple[str, dict, dict | None]]:
    """Что сделать с контрактами со скриншота: [(действие, данные, контракт в боте или None)].
    add — новый; update — уже в списке, обновить условия и срок; reopen — был в теневом списке, вернуть;
    skip_busy — в боте его уже взяли или он идёт; skip_game — в игре он выполнен или идёт."""
    by_key: dict[str, dict] = {}
    for c in existing:  # живой контракт важнее теневого с тем же названием
        k = name_key(c["name"])
        if k not in by_key or by_key[k]["status"] == "shadow":
            by_key[k] = c
    plan, seen = [], set()
    for item in found:
        k = name_key(item["name"])
        if not k or k in seen:
            continue
        seen.add(k)
        data = {"name": clean_name(item["name"]), "bills": parse_amount(item.get("bills")),
                "reward": parse_amount(item.get("reward")), "duration": parse_minutes(item.get("duration")) or 0,
                "ttl": parse_minutes(item.get("ttl")) or 0}
        c = by_key.get(k)
        if item.get("state") in ("done", "running"):
            plan.append(("skip_game", data, c))
        elif c is None:
            plan.append(("add", data, None))
        elif c["status"] == "open":
            plan.append(("update", data, c))
        elif c["status"] == "shadow":
            plan.append(("reopen", data, c))
        else:
            plan.append(("skip_busy", data, c))
    return plan


def person_words(name: str) -> list[str]:
    return re.findall(r"\w+", name.lower().replace("ё", "е"))


def match_crew(crew: list[dict], people: list[tuple[int, list[str]]]) -> tuple[dict[int, int], list[str]]:
    """Состав с карточки игры → {ID в Discord: векселя} и имена, которых не узнали.
    people — [(ID, [ник на сервере, имя, глобальное имя])] людей из семьи. Сначала ищем по имени и фамилии целиком,
    потом по одному имени; подходят двое (две Mona в семье) — не гадаем, имя уходит в «не узнал»."""
    matched: dict[int, int] = {}
    unknown: list[str] = []
    words_of = [(uid, [person_words(n) for n in names if n]) for uid, names in people]

    def hits(test) -> set[int]:
        return {uid for uid, variants in words_of if any(test(w) for w in variants)}

    for p in crew:
        words = person_words(p.get("name") or "")
        if not words:
            continue
        found = hits(lambda w: all(x in w for x in words)) or hits(lambda w: words[0] in w)
        if len(found) == 1 and (uid := next(iter(found))) not in matched:
            digits = re.search(r"\d+", str(p.get("bills") or "").replace(" ", ""))  # «38 векселей» → 38
            matched[uid] = int(digits.group()) if digits else 0
        else:
            unknown.append(p["name"])
    return matched, unknown


def treasury(amount: int, percent: float) -> int:
    return int(round(amount * percent / 100)) if percent > 0 else 0


def gather_step(now: int, gather_until: int, round_no: int, members: int, rounds: int) -> str:
    """Что делать со сбором: 'wait' — ждём, 'start' — есть состав, 'again' — ещё круг, 'shadow' — никто не пошёл."""
    if now < gather_until:
        return "wait"
    if members >= 2:
        return "start"
    return "again" if round_no < rounds else "shadow"


def week_bounds(now: datetime.datetime, weekday: int = 0) -> tuple[datetime.datetime, datetime.datetime]:
    """Неделя отчёта, в которую попадает now: с начала дня weekday до того же дня через 7 суток."""
    start = (now - datetime.timedelta(days=(now.weekday() - weekday) % 7)).replace(hour=0, minute=0, second=0,
                                                                                 microsecond=0)
    return start, start + datetime.timedelta(days=7)


def report_week(now: datetime.datetime, weekday: int, hour: int) -> tuple[datetime.datetime, datetime.datetime]:
    """Неделя, отчёт о которой уже пора выложить. Отчёт выходит в weekday после hour, а если бот в тот день
    не работал — позже на той же неделе (по ключу недели он не повторится)."""
    this_start, _ = week_bounds(now, weekday)
    due = now >= this_start + datetime.timedelta(hours=hour)
    return week_bounds(this_start - datetime.timedelta(days=7 if due else 14), weekday)


def weekly_totals(rows: list[tuple[int, int, int, int, int]], percent: float) -> list[dict]:
    """rows: (contract_id, reward, contract_bills, user_id, bills) → итоги по людям, больше векселей — выше."""
    by_contract: dict[int, dict] = {}
    for cid, reward, cbills, uid, bills in rows:
        c = by_contract.setdefault(cid, {"reward": reward, "bills": cbills, "shares": {}})
        c["shares"][uid] = bills
    people: dict[int, dict] = {}
    for c in by_contract.values():
        for uid, money in payouts(c["reward"], c["bills"], c["shares"]).items():
            p = people.setdefault(uid, {"user_id": uid, "contracts": 0, "bills": 0, "money": 0})
            p["contracts"] += 1
            p["bills"] += c["shares"][uid]
            p["money"] += money
    for p in people.values():
        p["treasury_bills"] = treasury(p["bills"], percent)
        p["treasury_money"] = treasury(p["money"], percent)
    return sorted(people.values(), key=lambda p: (-p["bills"], -p["money"]))


def money(n: int) -> str:
    return f"{n:,}$".replace(",", " ")


# ---------- база ----------
KEYS = ("id", "guild_id", "name", "bills", "reward", "duration", "ttl", "status", "leader_id", "expires_at",
        "gather_until", "gather_round", "started_at", "ends_at", "finished_at", "msg_id", "ends_notified",
        "created_by", "created_at")


async def get(cid: int) -> dict | None:
    row = await db.fetchone(f"SELECT {', '.join(KEYS)} FROM contracts WHERE id=?", (cid,))
    return dict(zip(KEYS, row)) if row else None


async def by_message(message_id: int) -> dict | None:
    row = await db.fetchone(f"SELECT {', '.join(KEYS)} FROM contracts WHERE msg_id=?", (message_id,))
    return dict(zip(KEYS, row)) if row else None


async def listing(guild_id: int, statuses: tuple[str, ...]) -> list[dict]:
    marks = ",".join("?" * len(statuses))
    rows = await db.fetchall(f"SELECT {', '.join(KEYS)} FROM contracts WHERE guild_id=? AND status IN ({marks}) "
                             "ORDER BY id", (guild_id, *statuses))
    return [dict(zip(KEYS, r)) for r in rows]


async def members(cid: int) -> dict[int, int]:
    return {uid: bills for uid, bills in
            await db.fetchall("SELECT user_id, bills FROM contract_members WHERE contract_id=? ORDER BY joined_at",
                              (cid,))}


async def set_member(cid: int, uid: int, bills: int):
    await db.execute("INSERT INTO contract_members (contract_id, user_id, bills, joined_at) VALUES (?,?,?,?) "
                     "ON CONFLICT(contract_id, user_id) DO UPDATE SET bills=excluded.bills",
                     (cid, uid, bills, int(time.time())))


async def update(cid: int, **fields):
    await db.execute(f"UPDATE contracts SET {', '.join(k + '=?' for k in fields)} WHERE id=?", (*fields.values(), cid))


async def create(guild_id: int, name: str, bills: int, reward: int, duration: int, ttl: int, user_id: int) -> int:
    now = int(time.time())
    return await db.insert("INSERT INTO contracts (guild_id, name, bills, reward, duration, ttl, status, expires_at, "
                           "created_by, created_at) VALUES (?,?,?,?,?,?,'open',?,?,?)",
                           (guild_id, name[:100], bills, reward, duration, ttl, now + ttl * 60 if ttl else None,
                            user_id, now))


async def move(cid: int, expect: str, **fields) -> bool:
    """Сменить состояние, только если контракт всё ещё в состоянии expect. False — кто-то успел раньше
    (две кнопки одновременно, таймер и кнопка)."""
    sets = ", ".join(k + "=?" for k in fields)
    return await db.execute_count(f"UPDATE contracts SET {sets} WHERE id=? AND status=?",
                                  (*fields.values(), cid, expect)) > 0


async def to_shadow(c: dict, expect: str | None = None) -> bool:
    """Убрать из списка в теневой. Одинаковых по названию в теневом списке не копим — держим одну запись."""
    if not await move(c["id"], expect or c["status"], status="shadow", leader_id=None, gather_until=None,
                      gather_round=0, started_at=None, ends_at=None, expires_at=None, ends_notified=0):
        return False
    await db.execute("DELETE FROM contracts WHERE guild_id=? AND status='shadow' AND name=? AND id<>?",
                     (c["guild_id"], c["name"], c["id"]))
    await db.execute("DELETE FROM contract_members WHERE contract_id=?", (c["id"],))
    return True


async def reopen(c: dict) -> bool:
    """Из теневого списка — снова в список, с тем же сроком."""
    now = int(time.time())
    return await move(c["id"], "shadow", status="open", expires_at=now + c["ttl"] * 60 if c["ttl"] else None,
                      msg_id=None)


# ---------- тексты ----------
def safe(name: str) -> str:
    """Название контракта вводят люди: упоминания в нём (@everyone, <@&роль>) не должны никого звать."""
    return discord.utils.escape_mentions(name)


def ping_role(guild: discord.Guild) -> discord.Role | None:
    name = cfg("ping_role", "") or config.ROLE_FAMILY_MEMBER
    return discord.utils.get(guild.roles, name=name)


def terms(c: dict) -> str:
    parts = []
    if c["bills"]:
        parts.append(f"📜 {c['bills']} векс.")
    if c["reward"]:
        parts.append(f"💰 {money(c['reward'])}")
    if c["duration"]:
        parts.append(f"⏱️ {fmt_minutes(c['duration'])}")
    return " · ".join(parts) or "без условий"


def fit(lines: list[str], limit: int) -> str:
    """Склеить строки, не обрезая их посередине (иначе рвётся упоминание <@id>), с пометкой «…и ещё N»."""
    out, size = [], 0
    for i, line in enumerate(lines):
        last = i == len(lines) - 1
        room = limit if last else limit - len(f"…и ещё {len(lines) - i}") - 1
        if size + len(line) > room:
            out.append(f"…и ещё {len(lines) - i}")
            break
        out.append(line)
        size += len(line) + 1
    return "\n".join(out)


def roster(c: dict, shares: dict[int, int]) -> str:
    pay = payouts(c["reward"], c["bills"], shares)
    lines = []
    for uid, bills in shares.items():
        crown = "👑 " if uid == c["leader_id"] else ""
        cash = f" → {money(pay[uid])}" if c["reward"] else ""
        lines.append(f"{crown}<@{uid}> — {bills} векс.{cash}")
    taken = sum(shares.values())
    if c["bills"]:
        left = c["bills"] - taken
        lines.append(f"Разобрано {taken}/{c['bills']}" + (f" · свободно {left}" if left > 0 else
                                                          " · ⚠️ взяли больше, чем есть" if left < 0 else ""))
    return fit(lines, 1024) or "—"


def card_embed(c: dict, shares: dict[int, int]) -> discord.Embed:
    """Сообщение контракта в канале: сбор → идёт → итог."""
    st = c["status"]
    if st == "gathering":
        title = f"📣 Сбор на контракт: {c['name']}"
        when_text = (f"До старта {when(c['gather_until'])} — или раньше по кнопке ▶."
                + (" **Повторный сбор.**" if c["gather_round"] > 1 else ""))
        colour = discord.Colour.gold()
    elif st == "active":
        title = f"🎯 Идёт контракт: {c['name']}"
        when_text = (f"Осталось {when(c['ends_at'])}" if c["ends_at"] else "Без таймера") + \
                    f" · начали <t:{c['started_at']}:t>"
        colour = discord.Colour.red()
    elif st == "done":
        title, when_text, colour = f"✅ Выполнен: {c['name']}", f"<t:{c['finished_at']}:f>", discord.Colour.green()
    elif st == "failed":
        title, when_text, colour = (f"❌ Провален: {c['name']}", f"<t:{c['finished_at']}:f>",
                                    discord.Colour.dark_grey())
    else:
        title, when_text, colour = f"👻 Снят: {c['name']}", "Никто не пошёл — контракт в теневом списке.", \
            discord.Colour.dark_grey()
    e = discord.Embed(title=title, description=f"{terms(c)}\n{when_text}", colour=colour)
    e.add_field(name=f"Состав — {len(shares)}", value=roster(c, shares), inline=False)
    if st == "gathering":
        e.set_footer(text="✋ Иду — укажи свои векселя · 👑 взявший может добавить людей из семьи и начать раньше")
    return e


async def panel_embed(guild: discord.Guild) -> discord.Embed:
    live = await listing(guild.id, STATUS_LIVE)
    shadow = await listing(guild.id, ("shadow",))
    e = discord.Embed(title="🎯 Контракты семьи", colour=COLOUR,
                      description="**🎯 Взять** — выбери контракт ниже. **➕ Добавить** — новый. "
                                  "**👻 Теневой список** — вернуть снятый контракт одной кнопкой.\n"
                                  "📷 Или пришли сюда скриншот «Списка контрактов» из игры — бот добавит всё сам, "
                                  "а скриншот карточки с составом — запишет, кто идёт и сколько векселей у каждого.")
    for title, status in (("🔴 Идут", "active"), ("📣 Сбор состава", "gathering"), ("🟢 Можно взять", "open")):
        group = [c for c in live if c["status"] == status]
        if not group:
            continue
        lines = []
        for c in group[:10]:
            if status == "open":
                tail = f" · пропадёт через {left(c['expires_at'])}" if c["expires_at"] else ""
            elif status == "gathering":
                tail = f" · <@{c['leader_id']}>, до старта {left(c['gather_until'])}"
            else:
                tail = f" · осталось {left(c['ends_at'])}" if c["ends_at"] else " · без таймера"
            lines.append(f"**{c['name']}** — {terms(c)}{tail}")
        if len(group) > 10:  # панель не разрастается: остальные — числом
            lines.append(f"…и ещё {len(group) - 10}" + (" (в меню «Взять» — первые 25)"
                                                       if status == "open" and len(group) > 25 else ""))
        e.add_field(name=f"{title} — {len(group)}", value=fit(lines, 1024), inline=False)
    if not live:
        e.add_field(name="Список пуст", value="Добавь контракт ➕ или верни из теневого списка 👻", inline=False)
    e.set_footer(text=f"В теневом списке: {len(shadow)}")
    return e


# ---------- окошки ----------
class ContractModal(discord.ui.Modal, title="➕ Новый контракт"):
    name = discord.ui.TextInput(label="Название контракта", max_length=100, placeholder="Например: Полярный взлёт")
    bills = discord.ui.TextInput(label="Векселя (всего за контракт)", required=False, max_length=10,
                                 placeholder="Например: 87")
    reward = discord.ui.TextInput(label="Награда, $", required=False, max_length=12, placeholder="Например: 8500")
    # подписи полей — не длиннее 45 символов (иначе Discord не откроет окно), пояснения — в подсказке
    duration = discord.ui.TextInput(label="Сколько идёт контракт", required=False, max_length=20,
                                    placeholder="Например: 2 ч 10 мин или 2:10 (пусто — без таймера)")
    ttl = discord.ui.TextInput(label="Сколько висит, пока не возьмут", required=False, max_length=20,
                               placeholder="Например: 24 ч 55 мин (пусто — висит всегда)")

    async def on_submit(self, interaction: discord.Interaction):
        name = clean_name(self.name.value)
        if not name:
            return await interaction.response.send_message("Напиши название контракта 🙂", ephemeral=True,
                                                           delete_after=15)
        duration, ttl = parse_minutes(self.duration.value), parse_minutes(self.ttl.value)
        if duration is None or ttl is None:
            bad = self.duration.value if duration is None else self.ttl.value
            return await interaction.response.send_message(
                f"Не понял время «{bad}». Пиши как в игре: **2 ч 10 мин**, **2:10** или просто минуты: **130**",
                ephemeral=True, delete_after=30)
        await create(interaction.guild.id, name, parse_amount(self.bills.value), parse_amount(self.reward.value),
                     duration, ttl, interaction.user.id)
        await interaction.response.send_message(f"✅ Контракт **{safe(name)}** в списке",
                                                ephemeral=True, delete_after=15)
        await refresh_panel(interaction.guild)


class ShareModal(discord.ui.Modal):
    """Сколько векселей берёшь. Для «взять» — ещё и запускает сбор."""
    bills = discord.ui.TextInput(label="Сколько векселей берёшь", max_length=6, placeholder="Например: 45")

    def __init__(self, cog: "Contracts", cid: int, take: bool, hint: str):
        super().__init__(title="🎯 Взять контракт" if take else "✋ Иду в контракт")
        self.cog, self.cid, self.take = cog, cid, take
        self.bills.placeholder = hint[:100]

    async def on_submit(self, interaction: discord.Interaction):
        if not any(ch.isdigit() for ch in self.bills.value):  # «много» не должно молча стать нулём
            return await interaction.response.send_message("Напиши число векселей, например: 45", ephemeral=True,
                                                           delete_after=15)
        bills = parse_amount(self.bills.value)
        c = await get(self.cid)
        if self.take:
            await self.cog.take(interaction, c, bills)
        else:
            await self.cog.join(interaction, c, interaction.user, bills)


class AddMemberView(discord.ui.View):
    """Взявший добавляет людей из семьи сам (с 0 векселей — каждый потом жмёт «✋ Иду» и вписывает свою долю)."""

    def __init__(self, cog: "Contracts", cid: int):
        super().__init__(timeout=180)
        self.cog, self.cid = cog, cid

    @discord.ui.select(cls=discord.ui.UserSelect, placeholder="Кого добавить (только из семьи)", max_values=10)
    async def pick(self, interaction: discord.Interaction, select):
        c = await get(self.cid)
        if not c or c["status"] not in ("gathering", "active"):
            return await interaction.response.edit_message(content="Контракт уже закончился", view=None)
        shares = await members(c["id"])
        added, skipped = [], []
        for m in select.values:
            if not isinstance(m, discord.Member) or m.bot or not in_family(m):
                skipped.append(m.mention)
            elif m.id not in shares:
                await set_member(c["id"], m.id, 0)
                added.append(m.mention)
        text = (f"✅ Добавил: {', '.join(added)}. Пусть нажмут ✋ Иду и впишут свои векселя."
                if added else "Никого нового не добавил.")
        if skipped:
            text += f"\n⛔ Не из семьи: {', '.join(skipped)}"
        await interaction.response.edit_message(content=text, view=None)
        await self.cog.redraw(interaction.guild, await get(c["id"]))


class ShadowView(discord.ui.View):
    def __init__(self, cog: "Contracts", items: list[dict]):
        super().__init__(timeout=180)
        self.cog = cog
        self.pick.options = [discord.SelectOption(label=c["name"][:100], value=str(c["id"]),
                                                  description=terms(c)[:100]) for c in items[-25:]]
        self.pick.max_values = len(self.pick.options)

    @discord.ui.select(placeholder="👻 Что вернуть в список (можно несколько)", options=[discord.SelectOption(label="-")])
    async def pick(self, interaction: discord.Interaction, select):
        back = []
        for v in select.values:
            c = await get(int(v))
            if c and c["guild_id"] == interaction.guild.id and await reopen(c):
                back.append(c["name"])
        await interaction.response.edit_message(content=f"✅ Вернул в список: {', '.join(back) or '—'}", view=None)
        await refresh_panel(interaction.guild)


class RemoveView(discord.ui.View):
    def __init__(self, items: list[dict]):
        super().__init__(timeout=120)
        self.pick.options = [discord.SelectOption(label=c["name"][:100], value=str(c["id"]),
                                                  description={"open": "в списке", "shadow": "в теневом списке"}
                                                  .get(c["status"], c["status"])) for c in items[-25:]]
        self.pick.max_values = len(self.pick.options)

    @discord.ui.select(placeholder="🗑️ Что удалить насовсем", options=[discord.SelectOption(label="-")])
    async def pick(self, interaction: discord.Interaction, select):
        for v in select.values:
            await db.execute("DELETE FROM contracts WHERE id=? AND guild_id=? AND status IN ('open','shadow')",
                             (int(v), interaction.guild.id))
        await interaction.response.edit_message(content=f"🗑️ Удалено: {len(select.values)}", view=None)
        await refresh_panel(interaction.guild)


class PanelView(discord.ui.View):
    """Главная панель в канале контрактов (кнопки живут и после перезапуска)."""

    def __init__(self, cog: "Contracts", open_items: list[dict] | None = None):
        super().__init__(timeout=None)
        self.cog = cog
        items = open_items or []
        self.take_select.options = [discord.SelectOption(label=c["name"][:100], value=str(c["id"]),
                                                         description=terms(c)[:100], emoji="🟢")
                                    for c in items[:25]] or [discord.SelectOption(label="Свободных контрактов нет",
                                                                                  value="none")]
        self.take_select.disabled = not items

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if in_family(interaction.user):
            return True
        await interaction.response.send_message("Это для участников семьи 🙂", ephemeral=True, delete_after=15)
        return False

    @discord.ui.select(placeholder="🎯 Взять контракт", custom_id="ct:take", options=[discord.SelectOption(label="-")],
                       row=0)
    async def take_select(self, interaction: discord.Interaction, select):
        if select.values[0] == "none":
            return await interaction.response.defer()
        c = await get(int(select.values[0]))
        if not c or c["status"] != "open":
            await interaction.response.send_message("Этот контракт уже взяли или сняли", ephemeral=True,
                                                    delete_after=15)
            return await refresh_panel(interaction.guild)
        hint = f"Всего {c['bills']} векс." if c["bills"] else "Сколько векселей твои"
        await interaction.response.send_modal(ShareModal(self.cog, c["id"], True, hint))

    @discord.ui.button(label="Добавить", emoji="➕", style=discord.ButtonStyle.success, custom_id="ct:add", row=1)
    async def add(self, interaction: discord.Interaction, _):
        await interaction.response.send_modal(ContractModal())

    @discord.ui.button(label="Теневой список", emoji="👻", custom_id="ct:shadow", row=1)
    async def shadow(self, interaction: discord.Interaction, _):
        items = await listing(interaction.guild.id, ("shadow",))
        if not items:
            return await interaction.response.send_message("Теневой список пуст", ephemeral=True, delete_after=15)
        await interaction.response.send_message("👻 Снятые контракты — верни нужные:", view=ShadowView(self.cog, items),
                                                ephemeral=True, delete_after=180)

    @discord.ui.button(label="Удалить", emoji="🗑️", custom_id="ct:del", row=1)
    async def remove(self, interaction: discord.Interaction, _):
        items = await listing(interaction.guild.id, ("open", "shadow"))
        if not items:
            return await interaction.response.send_message("Удалять нечего", ephemeral=True, delete_after=15)
        await interaction.response.send_message("Что удалить?", view=RemoveView(items), ephemeral=True,
                                                delete_after=120)

    @discord.ui.button(label="История", emoji="📜", custom_id="ct:hist", row=1)
    async def hist(self, interaction: discord.Interaction, _):
        await interaction.response.send_message(embed=await history_embed(interaction.guild), ephemeral=True,
                                                delete_after=180)

    @discord.ui.button(label="Неделя", emoji="📊", custom_id="ct:week", row=1)
    async def week(self, interaction: discord.Interaction, _):
        start, end = week_bounds(datetime.datetime.now(config.TIMEZONE), int(cfg("report_weekday", 0)))
        await interaction.response.send_message(embed=await report_embed(interaction.guild, start, end),
                                                ephemeral=True, delete_after=300)


class CardView(discord.ui.View):
    """Кнопки под сообщением контракта. Контракт находится по сообщению — кнопки живут и после перезапуска."""

    def __init__(self, cog: "Contracts", status: str | None = "gathering"):
        super().__init__(timeout=None)
        self.cog = cog
        if status is None:
            return
        if status == "active":
            self.remove_item(self.start)
            self.remove_item(self.cancel)
        else:
            self.remove_item(self.done)
            self.remove_item(self.fail)

    async def contract(self, interaction: discord.Interaction) -> dict | None:
        if not in_family(interaction.user):
            await interaction.response.send_message("Это для участников семьи 🙂", ephemeral=True, delete_after=15)
            return None
        c = await by_message(interaction.message.id)
        if not c or c["status"] not in ("gathering", "active"):
            await interaction.response.send_message("Контракт уже закончился", ephemeral=True, delete_after=15)
            return None
        return c

    async def leader(self, interaction: discord.Interaction, c: dict, crew: bool = False) -> bool:
        """Взявший контракт или администрация; crew — ещё и участники (итог отмечает любой из состава:
        взявший мог уйти, а контракт не должен висеть «идёт» вечно)."""
        if interaction.user.id == c["leader_id"] or interaction.user.guild_permissions.manage_guild:
            return True
        if crew and interaction.user.id in await members(c["id"]):
            return True
        await interaction.response.send_message("Итог отмечает тот, кто в составе" if crew else
                                                "Это может только взявший контракт 👑", ephemeral=True,
                                                delete_after=15)
        return False

    @discord.ui.button(label="Иду", emoji="✋", style=discord.ButtonStyle.success, custom_id="ct:join")
    async def join(self, interaction: discord.Interaction, _):
        if not (c := await self.contract(interaction)):
            return
        shares = await members(c["id"])
        left = c["bills"] - sum(shares.values()) if c["bills"] else 0
        hint = f"Свободно {left} из {c['bills']} векс." if c["bills"] else "Сколько векселей твои"
        await interaction.response.send_modal(ShareModal(self.cog, c["id"], False, hint))

    @discord.ui.button(label="Не иду", emoji="🚪", custom_id="ct:leave")
    async def leave(self, interaction: discord.Interaction, _):
        if not (c := await self.contract(interaction)):
            return
        if interaction.user.id == c["leader_id"]:
            return await interaction.response.send_message("Ты взял контракт — отмени его кнопкой ✖", ephemeral=True,
                                                           delete_after=15)
        await db.execute("DELETE FROM contract_members WHERE contract_id=? AND user_id=?", (c["id"], interaction.user.id))
        await interaction.response.send_message("🚪 Ты вышел из состава", ephemeral=True, delete_after=15)
        await self.cog.redraw(interaction.guild, c)

    @discord.ui.button(label="Добавить людей", emoji="👥", custom_id="ct:addm")
    async def add_members(self, interaction: discord.Interaction, _):
        if (c := await self.contract(interaction)) and await self.leader(interaction, c):
            await interaction.response.send_message("Кого взять с собой?", view=AddMemberView(self.cog, c["id"]),
                                                    ephemeral=True, delete_after=180)

    @discord.ui.button(label="Начать", emoji="▶️", style=discord.ButtonStyle.primary, custom_id="ct:start")
    async def start(self, interaction: discord.Interaction, _):
        if (c := await self.contract(interaction)) and await self.leader(interaction, c):
            await interaction.response.defer()
            await self.cog.start(interaction.guild, c)

    @discord.ui.button(label="Отменить", emoji="✖️", style=discord.ButtonStyle.danger, custom_id="ct:cancel")
    async def cancel(self, interaction: discord.Interaction, _):
        if (c := await self.contract(interaction)) and await self.leader(interaction, c):
            await interaction.response.defer()
            if not await move(c["id"], "gathering", status="open", leader_id=None, gather_until=None, gather_round=0,
                              msg_id=None, expires_at=int(time.time()) + c["ttl"] * 60 if c["ttl"] else None):
                return
            await db.execute("DELETE FROM contract_members WHERE contract_id=?", (c["id"],))
            await interaction.message.edit(content=None, embed=discord.Embed(
                description=f"✖️ {interaction.user.mention} отменил сбор на **{c['name']}** — контракт снова в списке",
                colour=discord.Colour.dark_grey()), view=None)
            await refresh_panel(interaction.guild)

    @discord.ui.button(label="Выполнен", emoji="✅", style=discord.ButtonStyle.success, custom_id="ct:done")
    async def done(self, interaction: discord.Interaction, _):
        if (c := await self.contract(interaction)) and await self.leader(interaction, c, crew=True):
            await interaction.response.defer()
            await self.cog.finish(interaction.guild, c, "done")

    @discord.ui.button(label="Провален", emoji="❌", custom_id="ct:fail")
    async def fail(self, interaction: discord.Interaction, _):
        if (c := await self.contract(interaction)) and await self.leader(interaction, c, crew=True):
            await interaction.response.defer()
            await self.cog.finish(interaction.guild, c, "failed")


# ---------- отчёты ----------
async def history_embed(guild: discord.Guild) -> discord.Embed:
    rows = await db.fetchall(f"SELECT {', '.join(KEYS)} FROM contracts WHERE guild_id=? AND status IN "
                             "('done','failed') ORDER BY finished_at DESC LIMIT 15", (guild.id,))
    lines = []
    for r in rows:
        c = dict(zip(KEYS, r))
        shares = await members(c["id"])
        icon = "✅" if c["status"] == "done" else "❌"
        who = ", ".join(f"<@{u}>" for u in shares) or "—"
        lines.append(f"{icon} **{c['name']}** · <t:{c['finished_at']}:f>\n　{who}")
    return discord.Embed(title="📜 История контрактов", description=fit(lines, 4000) or "Пока пусто.",
                         colour=COLOUR)


async def report_embed(guild: discord.Guild, start: datetime.datetime, end: datetime.datetime) -> discord.Embed:
    rows = await db.fetchall(
        "SELECT c.id, c.reward, c.bills, m.user_id, m.bills FROM contracts c JOIN contract_members m "
        "ON m.contract_id=c.id WHERE c.guild_id=? AND c.status='done' AND c.finished_at>=? AND c.finished_at<?",
        (guild.id, int(start.timestamp()), int(end.timestamp())))
    percent = float(cfg("treasury_percent", 0) or 0)
    people = weekly_totals(rows, percent)
    period = f"{start:%d.%m} – {(end - datetime.timedelta(days=1)):%d.%m}"
    e = discord.Embed(title=f"📊 Контракты за неделю {period}", colour=COLOUR)
    lines = []
    for i, p in enumerate(people[:25], 1):
        line = f"`{i}.` <@{p['user_id']}> — **{p['bills']}** векс. · {money(p['money'])} · контрактов: {p['contracts']}"
        if percent:
            line += f"\n　в казну: {p['treasury_bills']} векс. / {money(p['treasury_money'])}"
        lines.append(line)
    e.description = fit(lines, 4000) or "За эту неделю выполненных контрактов нет."
    done = len({r[0] for r in rows})
    tail = f" · в казну {percent:g}%: {money(sum(p['treasury_money'] for p in people))}" if percent else ""
    e.set_footer(text=f"Выполнено контрактов: {done} · векселей: {sum(p['bills'] for p in people)}{tail}")
    return e


# ---------- канал и панель ----------
_cog: "Contracts | None" = None  # загруженный модуль — для окошек, которые обновляют панель


async def refresh_panel(guild: discord.Guild):
    if _cog:
        await _cog.refresh_panel(guild)


class Contracts(commands.Cog):
    def __init__(self, bot: commands.Bot):
        global _cog
        self.bot = bot
        _cog = self
        self.panel_locks: dict[int, asyncio.Lock] = {}
        self.shown: dict[tuple[str, int], object] = {}  # что уже показано в сообщении — лишний раз не правим
        self.minute = 0
        bot.add_view(PanelView(self))
        bot.add_view(CardView(self, None))  # все кнопки карточки — чтобы работали после перезапуска
        self.tick.start()

    def cog_unload(self):
        self.tick.cancel()

    async def channel(self, guild: discord.Guild) -> discord.TextChannel | None:
        return await channel_for(guild, "contracts")

    async def refresh_panel(self, guild: discord.Guild):
        """Панель — одна: таймер и кнопки не должны одновременно удалять и присылать её заново."""
        async with self.panel_locks.setdefault(guild.id, asyncio.Lock()):
            await self._refresh_panel(guild)

    async def _refresh_panel(self, guild: discord.Guild):
        ch = await self.channel(guild)
        if not ch:
            return
        embed = await panel_embed(guild)
        open_items = await listing(guild.id, ("open",))
        view = PanelView(self, open_items)
        shown = (str(embed.to_dict()), tuple(c["id"] for c in open_items))
        mid = await db.get_setting(guild.id, "garage_contracts_msg")
        if mid:
            try:
                msg = await ch.fetch_message(int(mid))
                if msg.id == ch.last_message_id or not await self._below(ch, msg):
                    if self.shown.get(("panel", msg.id)) == shown:
                        return
                    self.shown[("panel", msg.id)] = shown
                    return await msg.edit(embed=embed, view=view)
                await msg.delete()  # под панелью много сообщений — опускаем её вниз
            except discord.HTTPException:
                pass
        msg = await ch.send(embed=embed, view=view)
        self.shown[("panel", msg.id)] = shown
        await db.set_setting(guild.id, "garage_contracts_msg", str(msg.id))

    @staticmethod
    async def _below(ch: discord.TextChannel, msg: discord.Message) -> bool:
        """Есть ли под панелью живые сообщения контрактов (тогда панель лучше опустить вниз)."""
        count = 0
        async for m in ch.history(after=msg, limit=6):
            count += 1
        return count >= 5

    async def redraw(self, guild: discord.Guild, c: dict):
        c = await get(c["id"])
        ch = await self.channel(guild)
        if not c or not ch or not c["msg_id"]:
            return
        view = CardView(self, c["status"]) if c["status"] in ("gathering", "active") else None
        embed = card_embed(c, await members(c["id"]))
        if self.shown.get(("card", c["msg_id"])) == (key := str(embed.to_dict())):
            return
        try:
            await ch.get_partial_message(c["msg_id"]).edit(embed=embed, view=view)
            self.shown[("card", c["msg_id"])] = key
        except discord.HTTPException:
            pass

    async def take(self, interaction: discord.Interaction, c: dict | None, bills: int):
        if not c or c["status"] != "open":
            return await interaction.response.send_message("Этот контракт уже взяли или сняли", ephemeral=True,
                                                           delete_after=15)
        ch = await self.channel(interaction.guild)
        if not ch:
            return await interaction.response.send_message("⚠️ Нет канала контрактов", ephemeral=True)
        now = int(time.time())
        minutes = int(cfg("gather_minutes", 10))
        if not await move(c["id"], "open", status="gathering", leader_id=interaction.user.id,
                          gather_until=now + minutes * 60, gather_round=1, expires_at=None):
            return await interaction.response.send_message("Этот контракт только что взял кто-то другой",
                                                           ephemeral=True, delete_after=15)
        await set_member(c["id"], interaction.user.id, bills)
        await interaction.response.send_message(f"🎯 Ты взял **{c['name']}**. Сбор состава — {minutes} мин.",
                                                ephemeral=True, delete_after=20)
        c = await get(c["id"])
        role = ping_role(interaction.guild)
        try:
            msg = await ch.send(content=f"{role.mention if role else '@here'} {interaction.user.mention} берёт "
                                        f"контракт **{safe(c['name'])}** — кто с ним? Жми ✋",
                                embed=card_embed(c, await members(c["id"])), view=CardView(self, "gathering"),
                                allowed_mentions=discord.AllowedMentions(roles=[role] if role else False,
                                                                         everyone=role is None, users=True))
        except discord.HTTPException:  # не смогли позвать — контракт снова свободен
            log.exception("Контракты: не получилось отправить сбор")
            await move(c["id"], "gathering", status="open", leader_id=None, gather_until=None, gather_round=0,
                       expires_at=now + c["ttl"] * 60 if c["ttl"] else None)
            await db.execute("DELETE FROM contract_members WHERE contract_id=?", (c["id"],))
            return await interaction.followup.send("⚠️ Не смог написать в канал контрактов — проверь права бота",
                                                   ephemeral=True)
        await update(c["id"], msg_id=msg.id)
        await self.refresh_panel(interaction.guild)

    async def join(self, interaction: discord.Interaction, c: dict | None, member: discord.Member, bills: int):
        if not c or c["status"] not in ("gathering", "active"):
            return await interaction.response.send_message("Контракт уже закончился", ephemeral=True, delete_after=15)
        await set_member(c["id"], member.id, bills)
        pay = payouts(c["reward"], c["bills"], await members(c["id"]))[member.id]
        cash = f" — это примерно {money(pay)}" if c["reward"] else ""
        await interaction.response.send_message(f"✋ Ты в составе **{c['name']}**: {bills} векс.{cash}",
                                                ephemeral=True, delete_after=20)
        await self.redraw(interaction.guild, c)

    async def start(self, guild: discord.Guild, c: dict):
        now = int(time.time())
        if not await move(c["id"], "gathering", status="active", started_at=now,
                          ends_at=now + c["duration"] * 60 if c["duration"] else None):
            return  # уже начали (кнопка и таймер одновременно) или отменили
        c = await get(c["id"])
        await self.redraw(guild, c)
        ch = await self.channel(guild)
        shares = await members(c["id"])
        if ch:  # правка сообщения не пингует — пишем отдельно, оно само исчезнет
            await ch.send(f"🎯 Контракт **{safe(c['name'])}** начался! " + " ".join(f"<@{u}>" for u in shares),
                          allowed_mentions=discord.AllowedMentions(users=True, roles=False, everyone=False),
                          delete_after=900)
        await self.refresh_panel(guild)

    async def finish(self, guild: discord.Guild, c: dict, status: str):
        if not await move(c["id"], "active", status=status, finished_at=int(time.time())):
            return  # итог уже отметили
        c = await get(c["id"])
        ch = await self.channel(guild)
        if ch and c["msg_id"]:
            try:
                await ch.get_partial_message(c["msg_id"]).edit(content=None, embed=card_embed(c, await members(c["id"])),
                                                               view=None)
            except discord.HTTPException:
                pass
        # выполненный/проваленный контракт — шаблоном в теневой список, чтобы потом взять снова одной кнопкой
        if not await db.fetchone("SELECT 1 FROM contracts WHERE guild_id=? AND name=? AND status IN "
                                 "('open','gathering','active','shadow')", (guild.id, c["name"])):
            await db.execute("INSERT INTO contracts (guild_id, name, bills, reward, duration, ttl, status, created_by, "
                             "created_at) VALUES (?,?,?,?,?,?,'shadow',?,?)",
                             (guild.id, c["name"], c["bills"], c["reward"], c["duration"], c["ttl"], c["created_by"],
                              int(time.time())))
        await self.refresh_panel(guild)

    # ---------- таймеры ----------
    @tasks.loop(seconds=30)
    async def tick(self):
        now = int(time.time())
        new_minute = now // 60 != self.minute  # остаток времени «8 ч 19 мин» обновляем раз в минуту
        self.minute = now // 60
        for guild in self.bot.guilds:
            try:  # одна ошибка (нет прав, Discord лёг) не должна остановить таймеры навсегда
                changed = False
                if len(self.shown) > 500:
                    self.shown.clear()
                for c in await listing(guild.id, STATUS_LIVE):
                    try:
                        changed |= await self.step(guild, c, now)
                        if new_minute and c["status"] in ("gathering", "active"):
                            await self.redraw(guild, c)
                        changed |= new_minute and bool(c["expires_at"] or c["gather_until"] or c["ends_at"])
                    except Exception:
                        log.exception("Контракты: таймер контракта %s", c["id"])
                if changed:
                    await self.refresh_panel(guild)
                await self.weekly_report(guild)
            except Exception:
                log.exception("Контракты: таймер сервера %s", guild.id)

    async def step(self, guild: discord.Guild, c: dict, now: int) -> bool:
        if c["status"] == "open":
            if c["expires_at"] and now >= c["expires_at"]:
                return await to_shadow(c, "open")
            return False
        if c["status"] == "gathering":
            action = gather_step(now, c["gather_until"], c["gather_round"], len(await members(c["id"])),
                                 int(cfg("gather_rounds", 2)))
            if action == "start":
                await self.start(guild, c)
            elif action == "again":
                if not await db.execute_count(
                        "UPDATE contracts SET gather_until=?, gather_round=? WHERE id=? AND status='gathering' "
                        "AND gather_round=?", (now + int(cfg("gather_minutes", 10)) * 60, c["gather_round"] + 1,
                                               c["id"], c["gather_round"])):
                    return False
                await self.redraw(guild, c)
                ch, role = await self.channel(guild), ping_role(guild)
                if ch:
                    await ch.send(f"{role.mention if role else ''} 📣 Ещё раз: на контракт **{safe(c['name'])}** "
                                  f"пока никто не пошёл, кроме <@{c['leader_id']}>. Жми ✋ в сообщении выше.",
                                  allowed_mentions=discord.AllowedMentions(roles=[role] if role else False,
                                                                           users=False, everyone=False),
                                  delete_after=600)
            elif action == "shadow":
                await self.drop(guild, c)
            return action != "wait"
        if c["status"] == "active" and c["ends_at"] and now >= c["ends_at"] and not c["ends_notified"]:
            if not await move(c["id"], "active", ends_notified=1):
                return False
            ch = await self.channel(guild)
            if ch:
                await ch.send(f"⏰ <@{c['leader_id']}>, время контракта **{safe(c['name'])}** вышло — отметь итог: "
                              "✅ Выполнен или ❌ Провален", delete_after=3600,
                              allowed_mentions=discord.AllowedMentions(users=True, roles=False, everyone=False))
        return False

    async def drop(self, guild: discord.Guild, c: dict):
        """Сбор не удался: сообщение — в «снят», контракт — в теневой список."""
        shares = await members(c["id"])
        if not await to_shadow(c, "gathering"):
            return
        ch = await self.channel(guild)
        if ch and c["msg_id"]:
            try:
                await ch.get_partial_message(c["msg_id"]).edit(
                    content=None, embed=card_embed({**c, "status": "shadow"}, shares), view=None)
            except discord.HTTPException:
                pass

    async def weekly_report(self, guild: discord.Guild):
        """Раз в неделю (день и час — в настройках) — итоги прошлой недели в канал контрактов."""
        now = datetime.datetime.now(config.TIMEZONE)
        start, end = report_week(now, int(cfg("report_weekday", 0)), int(cfg("report_hour", 12)))
        key = start.strftime("%Y-%m-%d")
        if await db.get_setting(guild.id, "contracts_report_week") == key:
            return
        if await db.fetchone("SELECT 1 FROM contracts WHERE guild_id=? AND status='done' AND finished_at>=? AND finished_at<?",
                             (guild.id, int(start.timestamp()), int(end.timestamp()))):
            ch = await self.channel(guild)
            if not ch:
                return
            try:
                await ch.send(embed=await report_embed(guild, start, end))
            except discord.Forbidden:  # писать в канал нельзя — не повторяем каждые 30 секунд
                log.warning("Контракты: нет прав отправить недельный отчёт в #%s", ch.name)
        await db.set_setting(guild.id, "contracts_report_week", key)  # после отправки: сбой сети — повторим

    @tick.before_loop
    async def before_tick(self):
        await self.bot.wait_until_ready()

    @commands.Cog.listener()
    async def on_ready(self):
        # названия, набранные до clean_name («Миссия <<Стальной Рубеж?»), — привести в порядок один раз
        for cid, name in await db.fetchall("SELECT id, name FROM contracts"):
            if clean_name(name) != name:
                await db.execute("UPDATE contracts SET name=? WHERE id=?", (clean_name(name), cid))
        for guild in self.bot.guilds:
            try:
                if discord.utils.find(lambda c: "Секта" in c.name or config.CAT_FAMILY in c.name, guild.categories):
                    await self.refresh_panel(guild)
            except discord.HTTPException:
                log.exception("Контракты: не получилось выложить панель")

    # ---------- скриншот из игры → контракты ----------
    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        """Скриншот «Списка контрактов» из игры в канале контрактов — бот сам добавляет и обновляет контракты."""
        if message.author.bot or not message.guild or not isinstance(message.author, discord.Member):
            return
        pics = [a for a in message.attachments if (a.content_type or "").startswith("image/")]
        if not pics or not in_family(message.author):
            return
        ch = await self.channel(message.guild)
        if not ch or message.channel.id != ch.id:
            return
        if not ai.ready():
            return await message.reply("📷 Читать скриншоты не могу: ИИ не подключён", delete_after=60,
                                       mention_author=False)
        try:
            await message.add_reaction("⏳")
        except discord.HTTPException:
            pass
        try:
            images = [(await a.read(), a.content_type) for a in pics[:4]]
            found = await ai.read_contracts(images)
            text = await self.import_contracts(message.guild, message.author.id, found)
        except ai.AIError as e:
            text = f"📷 Не получилось прочитать скриншот: {e}"
        except discord.HTTPException:
            text = "📷 Не смог скачать картинку — пришли её ещё раз"
        try:
            await message.remove_reaction("⏳", message.guild.me)
        except discord.HTTPException:
            pass
        await message.reply(text, delete_after=300, mention_author=False,
                            allowed_mentions=discord.AllowedMentions.none())

    async def import_contracts(self, guild: discord.Guild, user_id: int, found: list[dict]) -> str:
        plan = plan_import(found, await listing(guild.id, (*STATUS_LIVE, "shadow")))
        if not plan:
            return "📷 На скриншоте не нашёл контрактов. Нужен экран «Список контрактов» или карточка контракта."
        now, done = int(time.time()), {"add": [], "update": [], "reopen": [], "skip_busy": [], "skip_game": []}
        for action, d, c in plan:
            expires = now + d["ttl"] * 60 if d["ttl"] else None
            if action == "add":
                await create(guild.id, d["name"], d["bills"], d["reward"], d["duration"], d["ttl"], user_id)
            elif action in ("update", "reopen"):
                fields = {k: d[k] for k in ("bills", "reward", "duration") if d[k]}
                if d["ttl"]:
                    fields |= {"ttl": d["ttl"], "expires_at": expires}
                if action == "reopen":
                    if not await move(c["id"], "shadow", status="open", msg_id=None,
                                      expires_at=expires or (now + c["ttl"] * 60 if c["ttl"] else None)):
                        continue
                if fields:
                    await update(c["id"], **fields)
            done[action].append(d["name"])
        crew_lines = []
        for item in found:
            if item.get("crew") and item.get("state") != "done":
                crew_lines.append(await self.crew_from_game(guild, user_id, item))
        await self.refresh_panel(guild)
        names = {"add": "➕ Добавил", "update": "🔄 Обновил", "reopen": "👻 Вернул из теневого списка",
                 "skip_busy": "⏭️ Уже взяты у нас", "skip_game": "⏭️ В игре уже идут или выполнены"}
        lines = [f"{names[k]} ({len(v)}): " + ", ".join(safe(n) for n in v) for k, v in done.items() if v]
        return fit(["📷 **Контракты со скриншота**", *lines, *crew_lines,
                    "-# Проверь цифры в списке: ИИ может ошибиться. Время работы контракта видно в игре на его "
                    "карточке — пришли и её, если в списке его нет."], 1900)

    async def crew_from_game(self, guild: discord.Guild, user_id: int, item: dict) -> str:
        """Состав с карточки игры: записать людей с их векселями и начать контракт (если ещё не идёт)."""
        title = safe(clean_name(item["name"]))
        people = [(m.id, [m.display_name, m.name, m.global_name or ""]) for m in guild.members
                  if not m.bot and in_family(m)]
        shares, unknown = match_crew(item["crew"], people)
        miss = f" Не узнал в Discord: {', '.join(safe(n) for n in unknown)} — добавь кнопкой 👥." if unknown else ""
        if not shares:
            return f"👥 **{title}**: никого из состава не узнал среди семьи.{miss}"
        key = name_key(item["name"])
        live = [c for c in await listing(guild.id, (*STATUS_LIVE, "shadow")) if name_key(c["name"]) == key]
        c = next((c for c in live if c["status"] in ("gathering", "active")), None) \
            or next((c for c in live if c["status"] == "open"), None)
        if c is None:  # в игре контракт уже идёт, а у нас его нет или он в теневом — заводим заново
            shadow = next((c for c in live if c["status"] == "shadow"), None)
            if shadow and await move(shadow["id"], "shadow", status="open", msg_id=None, expires_at=None):
                c = await get(shadow["id"])
            else:
                cid = await create(guild.id, clean_name(item["name"]), parse_amount(item.get("bills")),
                                   parse_amount(item.get("reward")), parse_minutes(item.get("duration")) or 0, 0,
                                   user_id)
                c = await get(cid)
        ch = await self.channel(guild)
        if c["status"] == "open":
            if not ch or not await move(c["id"], "open", status="gathering", leader_id=user_id,
                                        gather_until=int(time.time()), gather_round=1, expires_at=None):
                return f"👥 **{title}**: не смог начать — проверь канал контрактов."
        await db.execute("DELETE FROM contract_members WHERE contract_id=?", (c["id"],))
        for uid, bills in shares.items():  # игра — главная: состав и доли как там
            await set_member(c["id"], uid, bills)
        c = await get(c["id"])
        if not c["msg_id"] and ch:
            try:
                msg = await ch.send(embed=card_embed(c, shares), view=CardView(self, c["status"]))
                await update(c["id"], msg_id=msg.id)
            except discord.HTTPException:
                log.warning("Контракты: не смог прислать карточку контракта со скриншота")
        if c["status"] == "gathering":
            await self.start(guild, await get(c["id"]))
        else:
            await self.redraw(guild, c)
        crew = ", ".join(f"<@{uid}> {bills} векс." for uid, bills in shares.items())
        return f"👥 **{title}**: состав из игры — {crew}. Контракт идёт.{miss}"

    @app_commands.command(name="contracts-report", description="Отчёт по контрактам за неделю")
    @app_commands.describe(weeks_ago="0 — эта неделя, 1 — прошлая и т.д.")
    @app_commands.guild_only()
    async def report_cmd(self, interaction: discord.Interaction, weeks_ago: app_commands.Range[int, 0, 52] = 0):
        if not in_family(interaction.user):
            return await interaction.response.send_message("Это для участников семьи 🙂", ephemeral=True)
        now = datetime.datetime.now(config.TIMEZONE) - datetime.timedelta(days=7 * weeks_ago)
        start, end = week_bounds(now, int(cfg("report_weekday", 0)))
        await interaction.response.send_message(embed=await report_embed(interaction.guild, start, end),
                                                ephemeral=True)


async def setup(bot: commands.Bot):
    await bot.add_cog(Contracts(bot))
