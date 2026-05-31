import discord
from discord.ext import commands
from utils.datajson import DataJSON

class Suggestions(commands.Cog):
    @commands.Cog.listener("on_message")
    async def on_message(self, message: discord.Message):
        if message.channel.id != DataJSON.get('suggestion_channel_id'):
            return
        
        if message.author.id == self.bot.user.id: #or message.author.guild_permissions.administrator:
            return

        # Try to delete the last message the bot sent in that channel
        try:
            last_message = await message.channel.fetch_message(int(DataJSON.get("suggestion_message")))
            await last_message.delete()
        except:
            pass

        await message.add_reaction("👍")
        await message.add_reaction("👎")

        suggestion_message = await message.channel.send(content="Thank you for your suggestion, " + message.author.mention)
        DataJSON.set("suggestion_message", suggestion_message.id)

    def __init__(self, bot):
        self.bot: commands.Bot = bot

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Suggestions(bot))