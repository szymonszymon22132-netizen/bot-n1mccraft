import discord
from discord.ext import commands
import os
import asyncio
from flask import Flask
from threading import Thread

# === MINI SERWER WEB DLA MONITORINGU 24/7 ===
app = Flask('')

@app.route('/')
def home():
    return "Bot N1MCCRAFT działa online 24/7!"

def run_server():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    """Uruchamia serwer www w osobnym wątku, aby nie blokować bota."""
    t = Thread(target=run_server)
    t.start()


# === KONFIGURACJA BOTA ===
# Tutaj wklej NOWY, zresetowany token. Nie pokazuj go nikomu w internecie!
TOKEN = 'MTQ5MzIwMjY5MDY0NDExNTUxNw.GCj2W1.hjownnGE7Y0aY6TXKcu2sN2uW1FW98koY3CBYg'

class MyBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.all()
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        print("--- Rozpoczynam ładowanie kategorii (Cogs) ---")
        
        if not os.path.exists('./cogs'):
            print("❌ BŁĄD: Folder o nazwie 'cogs' nie istnieje! Stwórz go.")
            return

        for filename in os.listdir('./cogs'):
            if filename.endswith('.py'):
                try:
                    await self.load_extension(f'cogs.{filename[:-3]}')
                    print(f'✅ Załadowano: {filename}')
                except Exception as e:
                    print(f'❌ Błąd w pliku {filename}: {e}')
        
        print("--- Synchronizacja komend / ---")
        try:
            await self.tree.sync()
            print("✅ Komendy slash gotowe!")
        except Exception as e:
            print(f"❌ Błąd synchronizacji komend slash: {e}")

bot = MyBot()

@bot.event
async def on_ready():
    print(f'🚀 Bot {bot.user} jest ONLINE i gotowy do pracy!')

# Start bota w trybie asynchronicznym
async def main():
    print(f"🌐 Uruchamianie serwera podtrzymującego połączenie...")
    keep_alive()
    
    async with bot:
        await bot.start(TOKEN)

if __name__ == "__main__":
    asyncio.run(main())