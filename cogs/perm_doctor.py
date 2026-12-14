"""🩺 Проверка прав бота: при запуске бот смотрит, хватает ли ему прав для своих функций (кинозал, личные комнаты,
контракты, возвращение ролей), и пишет в канал логов, чего не хватает и где это выдать.
Одно и то же не повторяет: сообщение приходит, только когда список проблем изменился.
"""
import hashlib
import logging

import discord
from discord.ext import commands

import config
import db

log = logging.getLogger(__name__)

# названия прав — как в настройках Discord, чтобы было понятно, где искать
NAMES = {
    "view_channel": "Просматривать канал",
    "send_messages": "Отправлять сообщения",
    "embed_links": "Встраивать ссылки",
    "manage_channels": "Управлять каналами",
    "manage_roles": "Управлять правами",
    "move_members": "Перемещать участников",
    "connect": "Подключаться",
    "speak": "Говорить",
    "view_audit_log": "Просматривать журнал аудита",
    "mention_everyone": "Упоминать @everyone, @here и все роли",
}


def missing(perms: discord.Permissions, need: tuple[str, ...]) -> list[str]:
    """Каких прав из need нет — по-русски, как они называются в Discord."""
    return [NAMES.get(p, p) for p in need if not getattr(perms, p)]


def line(where: str, what: str, lacks: list[str]) -> str:
    return f"**{where}** — {what}: нет права " + ", ".join(f"«{x}»" for x in lacks)


async def problems(guild: discord.Guild) -> list[str]:
    """Что не будет работать из-за прав бота. Пусто — всё в порядке."""
    me, out = guild.me, []
    if config.enabled("cinema"):
        from cogs.cinema_host import hall
        if ch := hall(guild):
            if lacks := missing(ch.permissions_for(me), ("view_channel", "send_messages", "manage_roles")):
                out.append(line(f"🔊 {ch.name}", "пульт кинозала (тишина, дать слово)", lacks))
    if config.enabled("voice_rooms"):
        seen = set()
        for (cid,) in await db.fetchall("SELECT channel_id FROM voice_creators"):
            creator = guild.get_channel(cid)
            if not creator or not creator.category or creator.category.id in seen:
                continue
            seen.add(creator.category.id)
            need = ("view_channel", "manage_channels", "manage_roles", "move_members")
            if lacks := missing(creator.category.permissions_for(me), need):
                out.append(line(f"📁 {creator.category.name}", "личные комнаты (создать, закрыть 🔒, переименовать)",
                                lacks))
    if config.enabled("family"):
        from cogs.contracts import ping_role
        from cogs.garage import CHANNELS
        if ch := discord.utils.get(guild.text_channels, name=CHANNELS["contracts"]):
            if lacks := missing(ch.permissions_for(me), ("view_channel", "send_messages", "embed_links")):
                out.append(line(f"# {ch.name}", "контракты", lacks))
            role = ping_role(guild)
            if role and not role.mentionable and not ch.permissions_for(me).mention_everyone:
                out.append(f"**# {ch.name}** — бот не сможет позвать роль **{role.name}** на контракт: включите "
                           "у роли «Позволить всем упоминать эту роль» или дайте боту право «Упоминать @everyone, "
                           "@here и все роли»")
    if lacks := missing(guild.me.guild_permissions, ("manage_roles",)):
        out.append(line("Сервер", "выдача ролей (анкета, возвращение ролей)", lacks))
    if lacks := missing(guild.me.guild_permissions, ("view_audit_log",)):
        out.append(line("Сервер", "отличить «ушёл сам» от кика при возвращении ролей", lacks))
    return out


class PermDoctor(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.checked = False

    @commands.Cog.listener()
    async def on_ready(self):
        if self.checked:  # on_ready приходит и после переподключения — проверяем один раз за запуск
            return
        self.checked = True
        for guild in self.bot.guilds:
            try:
                await self.report(guild)
            except Exception:
                log.exception("Проверка прав на %s", guild.name)

    async def report(self, guild: discord.Guild):
        found = await problems(guild)
        key = hashlib.sha1("\n".join(found).encode()).hexdigest()[:16]
        before = await db.get_setting(guild.id, "perm_doctor")
        if before == key:
            return
        ch = discord.utils.get(guild.text_channels, name=config.CH_ADMIN_LOG)
        if not found and before and ch:  # раньше чего-то не хватало, теперь всё выдали
            try:
                await ch.send(embed=discord.Embed(title="🩺 Права бота в порядке",
                                                  description="Всё, чего не хватало, выдано.",
                                                  colour=discord.Colour.green()))
            except discord.HTTPException:
                return
        elif found and ch:
            embed = discord.Embed(
                title="🩺 Боту не хватает прав",
                description="\n".join(f"• {x}" for x in found)[:4000]
                + "\n\nВыдать: правой кнопкой по каналу или категории → «Изменить» → «Права доступа» → роль бота. "
                  "Это сообщение придёт снова, только если список изменится.",
                colour=discord.Colour.orange())
            try:
                await ch.send(embed=embed)
            except discord.HTTPException:
                return
        elif found:
            log.warning("Боту не хватает прав на %s: %s", guild.name, "; ".join(found))
        await db.set_setting(guild.id, "perm_doctor", key)


async def setup(bot: commands.Bot):
    await bot.add_cog(PermDoctor(bot))
