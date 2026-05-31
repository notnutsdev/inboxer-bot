import discord
import datetime
from discord.ext import commands

def error_embed(ctx: commands.Context, error: str):
    """Returns a ready to use embed for errors."""
    return discord.Embed(
        color=discord.Color.red(),
        description=f":x: {error}",
        timestamp=datetime.datetime.now()
    ).set_author(
        name=ctx.author.name,
        icon_url=ctx.author.display_avatar
    ).set_footer(
        text=ctx.bot.user.name,
        icon_url=ctx.bot.user.display_avatar
    )

def success_embed(ctx: commands.Context, successmsg: str):
    """Returns a ready to use embed for success messages."""
    return discord.Embed(
        color=discord.Color.green(),
        description=f":white_check_mark: {successmsg}",
        timestamp=datetime.datetime.now()
    ).set_author(
        name=ctx.author.name,
        icon_url=ctx.author.display_avatar
    ).set_footer(
        text=ctx.bot.user.name,
        icon_url=ctx.bot.user.display_avatar
    )

def info_embed(ctx: commands.Context, infomsg: str):
    """Returns a ready to use embed for info messages."""
    return discord.Embed(
        color=discord.Color.blue(),
        description=f":information_source: {infomsg}",
        timestamp=datetime.datetime.now()
    ).set_author(
        name=ctx.author.name,
        icon_url=ctx.author.display_avatar
    ).set_footer(
        text=ctx.bot.user.name,
        icon_url=ctx.bot.user.display_avatar
    )

# Note to self: make a class so that I don't have to rewrite .set_author and .set_footer every time