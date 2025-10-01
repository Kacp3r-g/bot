import discord
from discord.ext import commands

# Enable intents so the bot can read messages and detect member joins
intents = discord.Intents.default()
intents.message_content = True
intents.members = True  # 👈 required for on_member_join

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')

# Event: runs when a new member joins the server
@bot.event
async def on_member_join(member):
    # Change "general" to the channel name you want the bot to send messages in
    channel = discord.utils.get(member.guild.text_channels, name="general")
    if channel:
        await channel.send(f"Witaj {member.mention} na serwerze! 🎉")

# Simple hello command
@bot.command()
async def hello(ctx):
    await ctx.send(f'Cześć, jestem bot {bot.user}!')

# Repeat text multiple times
@bot.command()
async def heh(ctx, text, count_heh: int = 5):
    await ctx.send((text + " ") * count_heh)

# Run the bot (put your bot token here)
bot.run("Token here")
