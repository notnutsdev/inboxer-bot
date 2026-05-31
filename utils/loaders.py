"""
Utility module for cog loading
"""
import pathlib
import discord
from discord.ext import commands

async def load_cog_dir(client: commands.Bot, dir: str) -> None:
    """Loads all cogs from the given dir name to the provided client."""
    for f in pathlib.Path(f"./{dir}").iterdir():
        if f.name.endswith(".py"):
            await client.load_extension(name=f"{dir}.{f.stem}")
            print(f"Loaded cog: {dir}.{f.stem}")