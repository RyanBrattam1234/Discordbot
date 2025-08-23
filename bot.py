import discord
from discord.ext import commands
from config import TOKEN  # Token aus separater Datei

# Intents definieren
intents = discord.Intents.default()
intents.message_content = True  # nötig für Nachrichten-Commands

bot = commands.Bot(command_prefix="!", intents=intents)

# Wenn Bot startet
@bot.event
async def on_ready():
    # Standard-Bio
    activity = discord.Game(name="MADE BY RYANBRATTAN")
    await bot.change_presence(status=discord.Status.online, activity=activity)
    print(f'Bot ist online als {bot.user}')

# !stop Befehl
@bot.command()
@commands.is_owner()  # nur der Besitzer kann den Bot stoppen
async def stop(ctx):
    await ctx.send("Bot wird heruntergefahren…")
    await bot.close()

# !info Befehl
@bot.command()
async def info(ctx):
    await ctx.send("🤖 Ich bin ein Bot erstellt von RYANBRATTAN!")

# !setbio Befehl
@bot.command()
@commands.is_owner()
async def setbio(ctx, *, text: str):
    activity = discord.Game(name=text)
    await bot.change_presence(status=discord.Status.online, activity=activity)
    await ctx.send(f"Bio wurde geändert zu: {text}")

# Bot starten
bot.run(TOKEN)
