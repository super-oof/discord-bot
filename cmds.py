import discord
import os
import random
import datetime
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
intents = discord.Intents.all()
client = commands.Bot(command_prefix="sudo ",intents=intents)
token = os.getenv('TOKEN')

@client.event
async def on_ready():
    print("Logged in as a bot {0.user}".format(client))


@client.command()
async def ping(ctx):
    await ctx.send('Pong!')

#ctx.author.top_role <= about_to_be_kicked_user.top_role

@client.command()
async def test(ctx, member: discord.Member):
    if ctx.author.top_role > member.top_role:
        print("Higher rank")
    else:
        print("Lower ranklt")

@client.command()
@commands.has_permissions(manage_messages = True)
async def rm(ctx, num: int):
    if num >= 0 and num <= 10:
        await ctx.channel.purge(limit=(num+1))
    

@client.command()
@commands.has_permissions(change_nickname = True)
async def mv(ctx, member: discord.Member, *, nickname: str):
    #star lets us have a parameter wit hspaces
    sender = ctx.author
    if len(nickname) > 32:
        await ctx.send("Nickname too long.")
        return
    await member.edit(nick=nickname)
    await ctx.send(f"Nickname changed")

@client.command()
@commands.has_permissions(kick_members = True)
async def kill(ctx, member: discord.Member):
    if ctx.author.top_role > member.top_role:
        if ctx.author == member:
            await ctx.send("don't kick yourself...")
            return
        else:
            await member.kick()

@client.command()
@commands.has_permissions(ban_members = True)
async def nuke(ctx, member: discord.Member):
    if ctx.author.top_role > member.top_role:
        if ctx.author == member:
            await ctx.send("don't kick yourself...")
            return
        else:
            await member.ban()

@client.command()
@commands.has_permissions(moderate_members = True)
async def halt(ctx, member: discord.Member, duration: int):
    if ctx.author.guild_permissions.moderate_members:
        if ctx.author == member:
            print("shush")
        else:
            print(duration, type(duration))
            await member.timeout(datetime.timedelta(seconds=duration), reason="Get good")
            await ctx.send(":skull:")


'''@client.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        print('No parameters???')'''


client.run(token)
