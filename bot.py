import discord
from discord.ext import commands
import os
from keep_alive import keep_alive   # لو ما عندك keep_alive بعد، احذف هذا السطر مؤقتاً

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# تحميل الألعاب
async def load_cogs():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            try:
                await bot.load_extension(f"cogs.{filename[:-3]}")
                print(f"✅ تم تحميل: {filename}")
            except Exception as e:
                print(f"❌ خطأ في تحميل {filename}: {e}")

@bot.event
async def on_ready():
    print(f"✅ البوت شغال: {bot.user}")
    await bot.change_presence(activity=discord.Game(name="ألعاب السيرفر 🎮"))
    await load_cogs()

# =============== التشغيل ===============
if name == "__main__":      # ← هذا هو الصحيح (مع الـ __ )
    keep_alive()                # لو ما سويت keep_alive بعد، احذف هذا السطر
    
    TOKEN = os.getenv("TOKEN")
    if not TOKEN:
        print("❌ ضع التوكن في Secrets (اسمها TOKEN)")
    else:
        bot.run(TOKEN)