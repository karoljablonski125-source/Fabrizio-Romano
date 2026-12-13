
import os
import discord
from discord import app_commands

OWNER_ID = 988146225142460476
TOKEN = os.getenv("DISCORD_TOKEN")

class MessageBot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = MessageBot()

@bot.tree.command(
    name="napisz",
    description="Wyślij własną wiadomość"
)
@app_commands.describe(tekst="Wiadomość do wysłania")
async def napisz(interaction: discord.Interaction, tekst: str):
    if interaction.user.id != OWNER_ID:
        await interaction.response.send_message(
            "Nie masz uprawnień.",
            ephemeral=True
        )
        return

    await interaction.response.send_message(
        tekst,
        allowed_mentions=discord.AllowedMentions.none()
    )

bot.run(TOKEN)
