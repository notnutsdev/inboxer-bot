import os
import asyncio
import threading
import pathlib
import discord
from discord.ext import commands
from dotenv import load_dotenv
from utils.status import change_status
from utils.loaders import load_cog_dir
from utils.embeds import error_embed
from utils.datajson import DataJSON

load_dotenv()

prefix = DataJSON.get("prefix")

class Bot(commands.Bot):
    def __init__(self, command_prefix, *, intents, **options):
        super().__init__(command_prefix, intents=intents, help_command=None, **options)

    async def on_ready(self):
        # Load all cogs
        await load_cog_dir(self, "cogs")
        
        print(f'Ready on client: {self.user.name}')
        threading.Thread(target=asyncio.run, args=(change_status(self),)).start()

    async def on_command_error(self, ctx: commands.Context, exception):
        print(type(exception), exception)
        # Check is it is a permission error
        if isinstance(exception, commands.errors.MissingPermissions):
            await ctx.send(embed=error_embed(ctx, "You are missing the necessary permissions to run this command."))
        elif isinstance(exception, commands.errors.CommandNotFound):
            await ctx.send(embed=error_embed(ctx, f"Command not found! For a complete list of commands, use `{ctx.prefix}help`"))
        elif isinstance(exception, commands.errors.BadArgument):
            await ctx.send(embed=error_embed(ctx, f"Invalid arguments provided. Usage: `{ctx.command.usage}`"))
        elif isinstance(exception, commands.errors.MissingRequiredArgument):
            await ctx.send(embed=error_embed(ctx, f"Missing required arguments. Usage: `{ctx.command.usage}`"))
        elif isinstance(exception, commands.errors.CommandInvokeError):
            await ctx.send(embed=error_embed(ctx, "It seems I am missing the necessary permissions to execute this command."))

    async def on_message(self, message: discord.Message):
        # When the bot is mentionned
        if self.user.mention in message.content:
            embed = discord.Embed(
                title=f"Hi, I'm {self.user.name}",
                description=f"My current prefix is: `{prefix}`.\nYou can see a list of everything I can do by typing: `{prefix}help`",
                color=discord.Color.orange()
            )
            return await message.channel.send(embed=embed, view=discord.ui.View().add_item(discord.ui.Button(url=DataJSON.get("support_server"), label="Support Server")).add_item(discord.ui.Button(url=DataJSON.get("website"), label="Website")))
        # Process command if the bot wasn't mentionned
        await self.process_commands(message)

bot = Bot(
    command_prefix=prefix,
    intents=discord.Intents.all()
)

if __name__ == "__main__":
    bot.run(token=os.environ.get('DISCORD_TOKEN'))