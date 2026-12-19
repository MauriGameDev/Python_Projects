import os
import discord

from discord import app_commands
from dotenv import load_dotenv

#Load configuration
load_dotenv()

TOKEN = os.environ["DISCORD_TOKEN"]
GUILD_ID = int(os.environ["GUILD_ID"])
CHANNEL_ID = int(os._Environ["CHANNEL_ID"])

GUILD = discord.object(id=GUILD_ID)