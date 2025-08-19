import discord
from discord.ext import commands
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            await ctx.send(f"Saved the image to ./{attachment.filename}")
            result = get_class(model_path="./model.h5", labels_path="labels.txt", image_path=f"./{attachment.filename}")
            
            if result == "Yenilebilir Bitkiler":
                await ctx.sent("Bu bitki güvenilir, zehirli değil. Güzelce yıkayıp tüketebilirsin:)")
            elif result == "Zehirli Bitkiler":
                await ctx.send("Bu bitki çok zehirli kesinlikle yenilmez hemen ordan uzaklaş:(")
            else:
                await ctx.send(f"tanımlanamayan sınıf: {reuslt} ")

    else:
        await ctx.send("You forgot to upload the image :(")


bot.run("")
