import os
import discord
from discord.ext import commands
from discord.ui import View, Button
from dotenv import load_dotenv
from keep_alive import keep_alive

# Cargar variables de entorno (.env)
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ⚡ CONFIGURACIÓN
ROLE_ID = 1412442563927081160  # 👤・Usuario (cambia por el ID del rol real)
CHANNEL_ID = 1412459308985225338  # Canal de verificación (cambia por el ID real)

class VerifyView(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(
            Button(
                label="Verifícate",
                style=discord.ButtonStyle.success,
                emoji="👤",
                custom_id="verify_button"
            )
        )

@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        await channel.send(
            "Haz clic en el botón para obtener el rol de **👤・Usuario**:",
            view=VerifyView()
        )

@bot.event
async def on_interaction(interaction: discord.Interaction):
    if interaction.data.get("custom_id") == "verify_button":
        role = interaction.guild.get_role(ROLE_ID)
        if role:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(
                f"✅ {interaction.user.mention}, ya tienes el rol **{role.name}**.",
                ephemeral=True
            )

# Mantener el bot vivo en Replit
keep_alive()

bot.run(TOKEN)
