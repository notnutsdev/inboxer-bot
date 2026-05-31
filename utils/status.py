import discord
import asyncio
from discord.ext import commands
from utils.datajson import DataJSON

DURATION = 10 # The duration of each status
STATUSES = DataJSON.get("statuses")

async def change_status(client: commands.Bot):
    index = 0
    while True:
        if index >= len(STATUSES):
            index = 0
        activity_text = STATUSES[index].format(guildcount=len(client.guilds), botname=client.user.name)
        await client.change_presence(activity=discord.Game(name=activity_text), status=discord.Status.dnd)
        index += 1
        await asyncio.sleep(DURATION)