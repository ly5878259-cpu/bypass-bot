import os
import discord
from discord import app_commands
import aiohttp

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

@client.event
async def on_ready():
    await tree.sync()
    print("✅ Bot online!")

@tree.command(name="bypass", description="Bypass a supported link")
async def bypass(interaction: discord.Interaction, url: str):
    await interaction.response.defer(thinking=True)

    api = f"https://api.abysm.lat/v2/free/bypass?url={url}"

    async with aiohttp.ClientSession() as session:
        async with session.get(api) as r:
            data = await r.json()

    await interaction.followup.send(data.get("result", "❌ Error"))

@tree.command(name="supported", description="Show supported services")
async def supported(interaction: discord.Interaction):
    async with aiohttp.ClientSession() as session:
        async with session.get("https://api.abysm.lat/v2/free/supported") as r:
            data = await r.json()

    await interaction.response.send_message(
        "\n".join(data.get("supported", [])) or "❌ None"
    )

client.run(TOKEN)
