import re
import discord
from discord.ext import commands
from typing import TypedDict, Union
from utils.colors import Colors

## Types
class GuildRRData(TypedDict):
    roles: list[discord.Role]
    custom_message: Union[str, None]

rr_data: dict[int, GuildRRData] = {}

### Util functions
def delete_guild_data(guild_id: int) -> None:
    """Deletes guild_id from the main rr_data dict"""
    try:
        del rr_data[guild_id]
    except:
        pass
    
### Views
RRIDS_REGEX = r"rr:(?P<id>[0-9]*)" # Regex for the Dynamic buttons
class DynamicRRButton(discord.ui.DynamicItem[discord.ui.Button], template=RRIDS_REGEX):
    def __init__(self, role: discord.Role):
        super().__init__(
            discord.ui.Button(
                label=role.name,
                custom_id=f"rr:{role.id}",
                style=discord.ButtonStyle.gray
            ),
        )

    @classmethod
    async def from_custom_id(cls, interaction: discord.Interaction, item: discord.ui.Button, match: re.Match[str]):
        role_id = int(match['id'])
        role = interaction.guild.get_role(role_id)
        return cls(role)

    async def callback(self, interaction):
        role_id = int(re.match(RRIDS_REGEX, interaction.data['custom_id'])['id'])
        role = interaction.guild.get_role(role_id)

        # Giving or removing the role from the user
        if not interaction.user.get_role(role_id):
            await interaction.user.add_roles(role)
            return await interaction.response.send_message(f"Gave you the role: `{role.name}`", ephemeral=True)
        
        await interaction.user.remove_roles(role)
        return await interaction.response.send_message(f"Removed the role: `{role.name}`", ephemeral=True)

class RRMenuView(discord.ui.View):
    def __init__(self, *, timeout = 180, guild_id: int = None):
        self.guild_id = guild_id
        rr_data[guild_id] = {}
        super().__init__(timeout=timeout)

        # Default items
        self.add_item(
            msg_btn := discord.ui.Button(
                label="Custom message",
                style=discord.ButtonStyle.gray
            )
        )
        msg_btn.callback = lambda i: i.response.send_modal(RRMessageModal())

    async def on_timeout(self):
        global rr_data
        delete_guild_data(self.guild_id)

class RRMenuRoleSelect(discord.ui.RoleSelect):
    def __init__(self, guild: discord.Guild, *, placeholder = None, min_values = 1, max_values = 1):
        self.guild = guild
        super().__init__(placeholder=placeholder, min_values=min_values, max_values=max_values)

    async def callback(self, interaction: discord.Interaction):
        global rr_data
        roles = []

        for i in interaction.data['values']:
            r = self.guild.get_role(int(i)) # Finding the actual role object
            roles.append(r)
        
        rr_data[self.guild.id]["roles"] = roles
        await interaction.response.defer()

class RRMenuSend(discord.ui.ChannelSelect):
    def __init__(self):
        super().__init__(channel_types=[discord.ChannelType.text], placeholder="Choose the channel you want the reaction role pannel to be sent", min_values=1, max_values=1)

    async def callback(self, interaction: discord.Interaction):
        global rr_data

        # If no role was provided
        if not rr_data.get(interaction.guild.id):
            return await interaction.response.send_message("Please add at least one role in the reaction role menu.", ephemeral=True)
        
        channel = interaction.guild.get_channel(int(interaction.data['values'][0]))
        view = discord.ui.View(timeout=None)
        roles = rr_data[interaction.guild.id]['roles']
        custom_message = rr_data[interaction.guild.id].get("custom_message") if rr_data[interaction.guild.id].get("custom_message") else "### Click the buttons bellow to get the following roles:\n" + '\n'.join(['- ' + r.mention for r in roles])

        for role in roles:
            view.add_item(
                DynamicRRButton(role)
            )

        await channel.send(embed=discord.Embed(description=custom_message, color=Colors.primary), view=view)
        
        delete_guild_data(interaction.guild.id) # Clearing guild data from memory

        await interaction.message.edit(content="Sent reaction role menu!", view=None, embed=None)
        await interaction.response.defer()

class RRMessageModal(discord.ui.Modal):
    def __init__(self):
        super().__init__(title="Custom reaction role message", timeout=None)
        self.add_item(
            discord.ui.TextInput(label="Message content", style=discord.TextStyle.paragraph, required=True)
        )

    async def on_submit(self, interaction: discord.Interaction):
        global rr_data
        message_content = interaction.data['components'][0]["components"][0]["value"]
        rr_data[interaction.guild.id]["custom_message"] = message_content
        return await interaction.response.send_message("Set new message that will be sent with the reaction roles", ephemeral=True)

#### Main Cog
class ReactionRoles(commands.Cog):
    bot: commands.Bot

    def __init__(self, bot):
        self.bot = bot

    async def cog_load(self):
        self.bot.add_dynamic_items(DynamicRRButton) # Adding the DynamicView item to the persistent items

    @commands.command(name="rr-config")
    async def test(self, ctx: commands.Context):
        view = RRMenuView(guild_id=ctx.guild.id)

        view.add_item(RRMenuRoleSelect(guild=ctx.guild, placeholder="Pick roles that should be added to the reaction role menu.", max_values=10))
        view.add_item(RRMenuSend())

        await ctx.send(embed=discord.Embed(title="New reaction role menu", description="Use the menu bellow to add roles to the menu", color=Colors.primary), view=view)

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(ReactionRoles(bot))