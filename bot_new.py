import discord
from config import TOKEN
from discord.ext import commands
from random_password import gen_pass 

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_redy():
    print(f'{bot.user} olarak giriş yaptik.')


@bot.command()
async def merhaba(ctx):
    await ctx.send(f'Selam! Ben {bot.user}, bir Discord sohbet botuyum')


@bot.command()
async def bye(ctx):
    await ctx.send("\U0001f642")


@bot.command()
async def password(ctx):
    await ctx.send("Rastgele sifreniz: "+ gen_pass(10))


@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')


@bot.command()
async def selamla(ctx, *, name):
    await ctx.send(f"Hello {name}")



    bot.run(TOKEN)
