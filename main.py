import discord
from discord.ext import commands
from model import pobieranie_class
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Cześć! Jestem botem, {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            fail_name=attachment.filename
            await attachment.save(f'./{fail_name}')
            await ctx.send(pobieranie_class(model_path="./keras_model.h5",labels_path="./labels.txt",image_path=f"./{fail_name}"))

bot.run()
