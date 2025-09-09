import discord
from discord.ext import commands
import datetime
import os

TOKEN = os.getenv('TOKEN')
PREFIX = "?"
STAFF_ROLE_ID = 1413417093436543027
ADMIN_ROLE_ID = 1401461446646173779

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix=PREFIX, intents=intents)

active_sessions = {}

# Custom role check
def has_role_id(role_id):
    async def predicate(ctx):
        return any(role.id == role_id for role in ctx.author.roles)
    return commands.check(predicate)

@bot.command()
@has_role_id(ADMIN_ROLE_ID)
async def promote(ctx, member: discord.Member, role: discord.Role):
    await member.add_roles(role)
    await ctx.send(f"✅ {member.mention} has been promoted to {role.name}!")

@bot.command()
@has_role_id(STAFF_ROLE_ID)
async def hostsession(ctx, *, session_name: str):
    time = datetime.datetime.now().strftime("%H:%M:%S")
    active_sessions[ctx.author.id] = {"name": session_name, "start": time}
    await ctx.send(f"🚨 Session **{session_name}** hosted by {ctx.author.mention} started at {time}!")

bot.run(TOKEN)
