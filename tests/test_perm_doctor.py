import discord

from cogs.perm_doctor import line, missing


def test_missing_names_permissions_as_discord_shows_them():
    perms = discord.Permissions(view_channel=True, send_messages=True)
    assert missing(perms, ("view_channel", "send_messages")) == []
    assert missing(perms, ("view_channel", "manage_roles", "manage_channels")) == ["Управлять правами",
                                                                                 "Управлять каналами"]
    text = line("🔊 Кинозал", "пульт кинозала", ["Управлять правами"])
    assert text == "**🔊 Кинозал** — пульт кинозала: нет права «Управлять правами»"
