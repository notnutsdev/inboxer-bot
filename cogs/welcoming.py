import discord
from discord.ext import commands
from utils.datajson import DataJSON
from utils.colors import Colors

class Welcoming(commands.Cog):
    @commands.Cog.listener("on_member_join")
    async def on_member_join(self, member: discord.Member):
        if member.guild.id != DataJSON.get('main_guild_id'):
            return
        
        await member.guild.get_channel(DataJSON.get('welcome_channel_id')).send(
            content=member.mention,
            embed=discord.Embed(
                color=Colors.primary,
                title="Welcome!",
                description=f"Welcome to the Inboxer.lol support server, {member.name}. We hope you enjoy yourself here! Make sure to check out the website and give us a star on GitHub."
            ),
            view=discord.ui.View().add_item(
                discord.ui.Button(style=discord.ButtonStyle.link, label="Website", url=DataJSON.get('website'))
            ).add_item(
                discord.ui.Button(style=discord.ButtonStyle.link, label="GitHub", url=DataJSON.get('github'))
            )
        )

    def __init__(self, bot):
        self.bot = bot

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Welcoming(bot))