from enum import member
from itertools import count
import json
import os
import random
import discord
import asyncio
from discord.ext import commands

money = 1000
count = 0

intents = discord.Intents.all()
intents.members = True
bot = commands.Bot(command_prefix='!', intents=intents)

#START BOT
@bot.event
async def on_ready():
    try:
     channel = bot.get_channel(1482795982621114592)
     if channel:
       await channel.send(f"{bot.user} успешно запустился")
    except Exception as e:
      print(f"ошибка: {e}")
    bot.loop.create_task(delayed_info())

async def delayed_info():
  while True:
    await asyncio.sleep(600)  # ждём 10 минут
    channel = bot.get_channel(1482709748129202176)  # ID канала
    if channel:
        try:
            msg = await channel.send("`!info` - информация\nЭто сообщение пропадёт через 1 минуту")
            await asyncio.sleep(60)
            await msg.delete()
        except Exception as e:
            print(f"Ошибка: {e}")


# GIVE ROLE
@bot.event
async def on_member_join(member):
    role_name = "Member"
    role = discord.utils.get(member.guild.roles, name=role_name)
    if role is None:
        print(f"Ошибка : роль {role_name} не найдена")
        return
    try:
        await member.add_roles(role)
        print(f"{member} успешно получил роль {role_name}")
    except Exception as e:
        print(f"{member} не получил роль из за ошибки: {e}")

#COMMAND BOT (INFO)
@bot.command()
async def info(ctx):
  await ctx.send(f"помощь :\n!clean число - очистить сообщения\n!warn @username - в разработке\nВсе вопросы к <@{1128080944037908660}>")

#COMMAND (CLEAN)
@bot.command()
async def clean(ctx, amount: int = 1):
    num = 1
    if amount < 0:
        await ctx.send("число должно быть больше 0 ")
        return
    if amount > 100:
        await ctx.send("число должно быть не больше 100")
        return
    delete = await ctx.channel.purge(limit=amount + 1)
    msg = await ctx.send(f"Удаленно {amount} сообщений ")
    await asyncio.sleep(3)
    await msg.delete()

#COMMAND WARN
@bot.command()
@commands.has_permissions(administrator=True)
async def warn(ctx, member: discord.Member = None):
    global count
    if member is None:
        await ctx.send(f"{ctx.author} у вас {count}/3 выговоров")
        return
    if member == ctx.author:
      await ctx.send(f"Ошибка : Вы не можете забанить сами-себя ")
      return
    if count > 3:
        await ctx.send(f"У игрока {member} максимальной количество выговоров")
        return
    await ctx.send(f"{ctx.author} эта функция пока в разработке...")

    #await ctx.send(f"{ctx.author} выдал выговор {member} {count}/3")
    #count = count + 1

@warn.error
async def error(ctx, error):
    if isinstance(error, commands.MemberNotFound):
        await ctx.send(f"Ошибка : Игрок {error.argument} не найден")

#@bot.command()
async def bal(ctx):
  await ctx.send(f"Ваш баланс : {money}")

#@bot.command()
async def rush(ctx):
  global money
  if money < 0:
    await ctx.send(f"{ctx.author}, ваш баланс 0 вы не можете играть(((")
    return
  num1 = random.uniform(-0.5,1.5)
  num2 = random.uniform(-0.5, 1.5)

  await ctx.send(f"Ваш начальный баланс {int(money)}")
  looz = money * num1 * num2
  lose = money - looz
  money = money - lose
  await asyncio.sleep(2)
  await ctx.send(f"Вы потеряли : {int(lose)}")
  await asyncio.sleep(3)
  await ctx.send(f"Ваш баланс после игры : {int(money)}")



bot.run(os.getenv("token"))