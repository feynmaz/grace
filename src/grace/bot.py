"""Discord bot: connects to Discord and writes messages to a channel."""

from __future__ import annotations

import discord
from discord.ext import commands

from .config import Settings


class Bot(commands.Bot):
    def __init__(self, settings: Settings) -> None:
        intents = discord.Intents.default()
        super().__init__(command_prefix="!", intents=intents)
        self.settings = settings

    async def on_ready(self) -> None:
        print(f"Logged in as {self.user} (id={self.user.id})")
        channel = self.get_channel(self.settings.channel_id)
        if channel is None:
            channel = await self.fetch_channel(self.settings.channel_id)
        if not isinstance(channel, discord.abc.Messageable):
            raise TypeError(f"Channel {self.settings.channel_id} is not a message channel")
        await channel.send("Grace bot is online.")


def run_bot(settings: Settings) -> None:
    bot = Bot(settings)
    bot.run(settings.token, log_handler=None)
