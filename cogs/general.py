import discord
from discord.ext import commands
from utils.colors import Colors


class GeneralCommands(commands.Cog):
    @commands.command("help")
    async def help_cmd(self, ctx: commands.Context):
        await ctx.send(embed=discord.Embed(
            color=Colors.primary,
            title="Help Menu",
            description="This bot is currently only used for internal server systems. No commands are available."
        ))

    def __init__(self, bot):
        self.bot = bot

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(GeneralCommands(bot))