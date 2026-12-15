"""🎬 Пульт кинозала: ведущий (администрация, «ведущие» из настроек и тот, кто показывает экран в зале)
управляет залом во время сеанса.

В чате голосового «🎬・Кинозал» бот держит пульт:
  • для всех: ✋ «Поднять руку» — попросить слово (и 🙌 опустить);
  • для ведущих: 🔇 «Тишина» — в зале говорят только ведущие и те, кому дали слово; 🔊 «Все говорят» — как было;
    🎤 «Дать слово» — выбрать из поднявших руку (или любого в зале), 🔕 «Забрать слово».
Тишина — это право «Говорить» на самом канале (а не серверный мьют), поэтому вышел из зала — говорит как обычно,
а перезапуск бота ничего не ломает. Ведущие задаются в программе: «Функции» → «Кинотеатр» → «Ведущие»
(роли или ID участников через запятую); кто включил демонстрацию экрана в зале — ведущий, пока её показывает.
"""
import logging

import discord
from discord import app_commands
from discord.ext import commands

import config
import db

log = logging.getLogger(__name__)
COLOUR = discord.Colour(0xE50914)
PANEL_TITLE = "🎬 Пульт кинозала"


def host_keys() -> set[str]:
    return {str(x).strip() for x in (config.S["cinema"].get("hosts") or []) if str(x).strip()}


def streams_in_hall(member: discord.Member) -> bool:
    """Показывает экран («демку») в кинозале — значит, он и ведёт сеанс."""
    v = getattr(member, "voice", None)
    return bool(v and v.self_stream and v.channel and v.channel.name == config.VC_CINEMA)


def is_host(member: discord.Member, keys: set[str] | None = None) -> bool:
    """Ведущий: администрация (управление каналами), роль/ID из настройки «Ведущие» или тот, кто сейчас
    показывает экран в кинозале."""
    keys = host_keys() if keys is None else keys
    perms = member.guild_permissions
    if perms.administrator or perms.manage_channels or streams_in_hall(member):
        return True
    return str(member.id) in keys or any(r.name in keys or str(r.id) in keys for r in member.roles)


def hall(guild: discord.Guild) -> discord.VoiceChannel | None:
    return discord.utils.get(guild.voice_channels, name=config.VC_CINEMA)


def is_quiet(ch: discord.VoiceChannel) -> bool:
    return ch.overwrites_for(ch.guild.default_role).speak is False


def panel_embed(ch: discord.VoiceChannel, hands: list[int]) -> discord.Embed:
    state = "🔇 **Тишина**: говорят ведущие и те, кому дали слово" if is_quiet(ch) else "🔊 Все могут говорить"
    e = discord.Embed(title=PANEL_TITLE, colour=COLOUR,
                      description=f"{state}\n✋ Хочешь что-то сказать во время тишины — подними руку.")
    if hands:
        e.add_field(name=f"✋ Подняли руку — {len(hands)}", value=" ".join(f"<@{u}>" for u in hands)[:1024])
    e.set_footer(text="🔇 🔊 🎤 🔕 — для ведущих")
    return e


class GiveView(discord.ui.View):
    """Ведущему: кому дать слово — сначала поднявшие руку, потом остальные в зале."""

    def __init__(self, cog: "CinemaHost", ch: discord.VoiceChannel, give: bool):
        super().__init__(timeout=120)
        self.cog, self.ch, self.give = cog, ch, give
        hands = cog.hands.get(ch.guild.id, [])
        people = [m for m in ch.members if not m.bot]
        if give:
            people.sort(key=lambda m: (m.id not in hands, hands.index(m.id) if m.id in hands else 0))
        else:  # забрать можно только выданное пультом слово, не у ведущих
            people = [m for m in people if m.id in cog.granted.get(ch.guild.id, set()) and not is_host(m)]
        self.pick.options = [discord.SelectOption(label=m.display_name[:100], value=str(m.id),
                                                  emoji="✋" if m.id in hands else None) for m in people[:25]] \
            or [discord.SelectOption(label="Никого нет", value="none")]
        self.pick.disabled = not people
        self.pick.placeholder = "🎤 Кому дать слово" if give else "🔕 У кого забрать слово"

    @discord.ui.select(options=[discord.SelectOption(label="-")])
    async def pick(self, interaction: discord.Interaction, select):
        member = self.ch.guild.get_member(int(select.values[0])) if select.values[0] != "none" else None
        if member is None:
            return await interaction.response.edit_message(content="Никого не выбрал", view=None)
        await interaction.response.defer()  # права канала могут меняться дольше 3 секунд
        try:
            await self.cog.set_floor(self.ch, member, self.give, interaction.user)
        except discord.HTTPException:
            return await interaction.edit_original_response(content="⚠️ Не хватает прав на кинозал", view=None)
        self.cog.lower(self.ch.guild.id, member.id)
        text = f"🎤 {member.mention} может говорить" if self.give else f"🔕 {member.mention} больше не говорит"
        await interaction.edit_original_response(content=text, view=None)
        await self.cog.refresh(self.ch)


class RemoteView(discord.ui.View):
    def __init__(self, cog: "CinemaHost"):
        super().__init__(timeout=None)
        self.cog = cog

    async def host_only(self, interaction: discord.Interaction) -> discord.VoiceChannel | None:
        if not is_host(interaction.user):
            await interaction.response.send_message("Это кнопка ведущего 🎬", ephemeral=True, delete_after=15)
            return None
        ch = hall(interaction.guild)
        if ch is None:
            await interaction.response.send_message("Не нашёл кинозал", ephemeral=True, delete_after=15)
        return ch

    @discord.ui.button(label="Поднять руку", emoji="✋", style=discord.ButtonStyle.primary, custom_id="cinhost:hand")
    async def hand(self, interaction: discord.Interaction, _):
        ch = hall(interaction.guild)
        voice = interaction.user.voice
        if not ch or not voice or voice.channel != ch:
            return await interaction.response.send_message("Сначала зайди в кинозал 🎬", ephemeral=True,
                                                           delete_after=15)
        hands = self.cog.hands.setdefault(interaction.guild.id, [])
        if interaction.user.id not in hands:
            hands.append(interaction.user.id)
        await interaction.response.send_message("✋ Рука поднята — ведущий увидит", ephemeral=True, delete_after=15)
        await self.cog.refresh(ch)

    @discord.ui.button(label="Опустить", emoji="🙌", custom_id="cinhost:lower")
    async def lower_btn(self, interaction: discord.Interaction, _):
        self.cog.lower(interaction.guild.id, interaction.user.id)
        await interaction.response.send_message("🙌 Рука опущена", ephemeral=True, delete_after=10)
        if ch := hall(interaction.guild):
            await self.cog.refresh(ch)

    @discord.ui.button(label="Тишина", emoji="🔇", style=discord.ButtonStyle.danger, custom_id="cinhost:quiet", row=1)
    async def quiet(self, interaction: discord.Interaction, _):
        if ch := await self.host_only(interaction):
            await interaction.response.defer()
            await self.cog.safe_quiet(interaction, ch, True)

    @discord.ui.button(label="Все говорят", emoji="🔊", style=discord.ButtonStyle.success, custom_id="cinhost:loud",
                       row=1)
    async def loud(self, interaction: discord.Interaction, _):
        if ch := await self.host_only(interaction):
            await interaction.response.defer()
            await self.cog.safe_quiet(interaction, ch, False)

    @discord.ui.button(label="Дать слово", emoji="🎤", custom_id="cinhost:give", row=1)
    async def give(self, interaction: discord.Interaction, _):
        if ch := await self.host_only(interaction):
            await interaction.response.send_message(view=GiveView(self.cog, ch, True), ephemeral=True,
                                                    delete_after=120)

    @discord.ui.button(label="Забрать слово", emoji="🔕", custom_id="cinhost:take", row=1)
    async def take(self, interaction: discord.Interaction, _):
        if ch := await self.host_only(interaction):
            await self.cog.granted_for(ch.guild.id)  # после перезапуска — из базы
            await interaction.response.send_message(view=GiveView(self.cog, ch, False), ephemeral=True,
                                                    delete_after=120)


class CinemaHost(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.hands: dict[int, list[int]] = {}   # сервер → кто поднял руку (по порядку)
        self.panels: dict[int, int] = {}        # сервер → сообщение пульта
        self.granted: dict[int, set[int]] = {}  # сервер → кому пульт дал «Говорить» (снимаем только их)
        bot.add_view(RemoteView(self))

    def lower(self, guild_id: int, user_id: int):
        hands = self.hands.get(guild_id, [])
        if user_id in hands:
            hands.remove(user_id)

    async def granted_for(self, guild_id: int) -> set[int]:
        """Кому пульт дал слово. Хранится в базе: после перезапуска бот всё равно снимет выданное им."""
        if guild_id not in self.granted:
            raw = await db.get_setting(guild_id, "cinema_granted") or ""
            self.granted[guild_id] = {int(x) for x in raw.split(",") if x.isdigit()}
        return self.granted[guild_id]

    async def save_granted(self, guild_id: int):
        await db.set_setting(guild_id, "cinema_granted", ",".join(map(str, sorted(self.granted.get(guild_id, ())))))

    async def set_floor(self, ch: discord.VoiceChannel, member: discord.abc.User, speak: bool, by=None):
        """Дать/забрать «Говорить» на канале. Пульт помнит, кому дал, и снимает только своё."""
        granted = await self.granted_for(ch.guild.id)
        ow = ch.overwrites_for(member)
        if speak:
            if ow.speak is True:
                return  # уже может (например, выдала администрация) — не трогаем и не считаем своим
            ow.speak = True
        else:
            if member.id not in granted:
                return
            ow.speak = None
        await ch.set_permissions(member, overwrite=None if ow.is_empty() else ow,
                                 reason=f"Пульт кинозала: {by}" if by else "Пульт кинозала")
        (granted.add if speak else granted.discard)(member.id)  # после успеха: не вышло — не считаем выданным
        await self.save_granted(ch.guild.id)

    async def set_quiet(self, ch: discord.VoiceChannel, quiet: bool, by: discord.Member):
        """Тишина: @everyone не говорит, ведущие в зале — говорят. Отмена: как было, выданное пультом слово
        снимается (права, выставленные администрацией вручную, не трогаем)."""
        everyone = ch.overwrites_for(ch.guild.default_role)
        everyone.speak = False if quiet else None
        await ch.set_permissions(ch.guild.default_role, overwrite=None if everyone.is_empty() else everyone,
                                 reason=f"Пульт кинозала: {by}")
        if quiet:
            keys = host_keys()
            for m in ch.members:
                if not m.bot and is_host(m, keys):
                    await self.set_floor(ch, m, True, "ведущий говорит в тишине")
        else:
            for uid in list(await self.granted_for(ch.guild.id)):
                # ушёл с сервера — его разрешение на канале всё равно висит, снимаем по пользователю
                who = ch.guild.get_member(uid) or self.bot.get_user(uid)
                if who is None:
                    try:
                        who = await self.bot.fetch_user(uid)
                    except discord.HTTPException:
                        continue
                await self.set_floor(ch, who, False)
            self.granted[ch.guild.id] = set()
            await self.save_granted(ch.guild.id)
            self.hands.pop(ch.guild.id, None)
        await self.refresh(ch)

    async def safe_quiet(self, interaction: discord.Interaction, ch: discord.VoiceChannel, quiet: bool):
        try:
            await self.set_quiet(ch, quiet, interaction.user)
        except discord.HTTPException:
            log.exception("Пульт кинозала")
            await interaction.followup.send("⚠️ Боту не хватает прав «Управлять каналом» на кинозале", ephemeral=True)

    async def refresh(self, ch: discord.VoiceChannel, resend: bool = False):
        """Пульт в чате кинозала: правим на месте, а если его нет — присылаем."""
        embed = panel_embed(ch, self.hands.get(ch.guild.id, []))
        mid = self.panels.get(ch.guild.id)
        if mid and not resend:
            try:
                return await ch.get_partial_message(mid).edit(embed=embed, view=RemoteView(self))
            except discord.HTTPException:
                pass
        if mid:
            try:
                await ch.get_partial_message(mid).delete()
            except discord.HTTPException:
                pass
        try:
            msg = await ch.send(embed=embed, view=RemoteView(self))
            self.panels[ch.guild.id] = msg.id
        except discord.HTTPException:
            log.warning("Не получилось прислать пульт кинозала")

    @commands.Cog.listener()
    async def on_voice_state_update(self, member: discord.Member, before, after):
        ch = hall(member.guild)
        if ch is None or member.bot:
            return
        try:
            if before.channel == ch and after.channel != ch:
                self.lower(member.guild.id, member.id)
                await self.set_floor(ch, member, False)  # слово — только на этот раз
                if not any(not m.bot for m in ch.members) and is_quiet(ch):  # зал опустел — снимаем тишину
                    await self.set_quiet(ch, False, member.guild.me)
            elif after.channel == ch and before.channel == ch and after.self_stream and not before.self_stream:
                if is_quiet(ch):  # включил демонстрацию в тихом зале — он ведёт, значит говорит
                    await self.set_floor(ch, member, True, "ведущий говорит в тишине")
                if member.guild.id not in self.panels:
                    await self.refresh(ch, resend=True)
            elif after.channel == ch and before.channel != ch and is_host(member):
                if is_quiet(ch):  # ведущий пришёл в тихий зал — он говорит
                    await self.set_floor(ch, member, True, "ведущий говорит в тишине")
                if member.guild.id not in self.panels:
                    await self.refresh(ch, resend=True)  # пульт под рукой
        except discord.HTTPException:
            log.warning("Пульт кинозала: не хватает прав на канал")

    @app_commands.command(name="cinema-remote", description="Пульт кинозала: тишина, поднять руку, дать слово")
    @app_commands.guild_only()
    async def remote(self, interaction: discord.Interaction):
        ch = hall(interaction.guild)
        if ch is None:
            return await interaction.response.send_message("Не нашёл кинозал", ephemeral=True)
        await interaction.response.defer(ephemeral=True)  # пульт присылается дольше 3 секунд, что даёт Discord
        # заново (вниз чата) присылает только ведущий — иначе любой мог бы засыпать чат пультами
        await self.refresh(ch, resend=is_host(interaction.user))
        await interaction.followup.send(f"🎬 Пульт — в чате {ch.mention}", ephemeral=True)


async def setup(bot: commands.Bot):
    await bot.add_cog(CinemaHost(bot))
