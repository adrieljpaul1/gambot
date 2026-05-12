import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import database as db

load_dotenv()
db.setup()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

async def main():
    async with bot:
        await bot.load_extension("cogs.economy")
        await bot.load_extension("cogs.games")
        await bot.start(os.getenv("TOKEN"))

import asyncio
asyncio.run(main())
