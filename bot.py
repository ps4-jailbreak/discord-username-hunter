import os
import random
import threading
from flask import Flask
import discord
from discord import app_commands
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("Missing DISCORD_TOKEN environment variable.")

app = Flask(__name__)

@app.get("/")
def health():
    return {"status": "ok", "service": "discord-username-hunter"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)
tracked = set()

PREFIXES = ["nova", "vex", "zy", "neo", "luma", "xeno", "qiro", "kai", "zen"]
SUFFIXES = ["x", "ix", "on", "ly", "zen", "byte", "xo", "io", "ex"]

@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Logged in as {bot.user}; synced {len(synced)} commands.")
    except Exception as exc:
        print(f"Command sync failed: {exc}")

@bot.tree.command(name="ideas", description="Generate memorable username ideas")
@app_commands.describe(count="Number of ideas (1-10)")
async def ideas(interaction: discord.Interaction, count: app_commands.Range[int, 1, 10] = 5):
    results = set()
    while len(results) < count:
        results.add(random.choice(PREFIXES) + random.choice(SUFFIXES))
    await interaction.response.send_message(
        "**Username ideas**\n" + "\n".join(f"`{name}`" for name in sorted(results))
        + "\n\nAvailability is not verified. Check candidates through Discord's official interface.",
        ephemeral=True,
    )

@bot.tree.command(name="track", description="Add a username candidate to your list")
@app_commands.describe(username="Candidate username")
async def track(interaction: discord.Interaction, username: str):
    username = username.strip().lower()
    if not username or len(username) > 32:
        await interaction.response.send_message("Enter a candidate between 1 and 32 characters.", ephemeral=True)
        return
    if username in tracked:
        await interaction.response.send_message(f"`{username}` is already tracked.", ephemeral=True)
        return
    tracked.add(username)
    await interaction.response.send_message(
        f"Added `{username}`. This bot does not automatically verify availability.",
        ephemeral=True,
    )

@bot.tree.command(name="watchlist", description="Show tracked username candidates")
async def watchlist(interaction: discord.Interaction):
    if not tracked:
        await interaction.response.send_message("Your watch list is empty.", ephemeral=True)
        return
    await interaction.response.send_message(
        "**Tracked candidates**\n" + "\n".join(f"• `{name}`" for name in sorted(tracked)),
        ephemeral=True,
    )

@bot.tree.command(name="untrack", description="Remove a username candidate")
@app_commands.describe(username="Candidate to remove")
async def untrack(interaction: discord.Interaction, username: str):
    username = username.strip().lower()
    if username in tracked:
        tracked.remove(username)
        await interaction.response.send_message(f"Removed `{username}`.", ephemeral=True)
    else:
        await interaction.response.send_message("That candidate is not tracked.", ephemeral=True)

def run_discord():
    bot.run(TOKEN)

if __name__ == "__main__":
    threading.Thread(target=run_discord, daemon=True).start()
    port = int(os.getenv("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)
