import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True
intents.reactions = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

sesiones = {}

@bot.event
async def on_ready():
    print(f"✅ Bot conectado como {bot.user}")
    print(f'Bot está en {len(bot.guilds)} servidores')
    print('El bot está activo y funcionando 24/7')

@bot.command()
async def session(ctx):
    await ctx.message.delete()
    mensaje = await ctx.send("@everyone ⚔️ ¡Nueva sesión iniciada! Reacciona con ⚔️ para unirte.")
    await mensaje.add_reaction("⚔️")
    sesiones[ctx.guild.id] = {"mensaje_id": mensaje.id, "jugadores": []}

@bot.event
async def on_reaction_add(reaction, user):
    if user.bot:
        return
    for guild_id, sesion in sesiones.items():
        if reaction.message.id == sesion["mensaje_id"] and str(reaction.emoji) == "⚔️":
            if user not in sesion["jugadores"]:
                sesion["jugadores"].append(user)
                print(f"{user.name} se unió a la sesión.")
            break

@bot.command()
async def equipos(ctx):
    await ctx.message.delete()
    if ctx.guild.id not in sesiones or not sesiones[ctx.guild.id]["jugadores"]:
        await ctx.send("❌ No hay ninguna sesión activa con jugadores.")
        return
    jugadores = sesiones[ctx.guild.id]["jugadores"]
    random.shuffle(jugadores)
    mitad = len(jugadores) // 2
    equipo1 = jugadores[:mitad]
    equipo2 = jugadores[mitad:]
    msg = "**⚔️ EQUIPOS FORMADOS ⚔️**\n\n"
    msg += "**Equipo 1:**\n" + "\n".join([p.mention for p in equipo1]) + "\n\n"
    msg += "**Equipo 2:**\n" + "\n".join([p.mention for p in equipo2])
    await ctx.send(msg)

@bot.command()
async def reroll(ctx):
    await ctx.message.delete()
    if ctx.guild.id not in sesiones or not sesiones[ctx.guild.id]["jugadores"]:
        await ctx.send("❌ No hay ninguna sesión activa para reorganizar.")
        return
    jugadores = sesiones[ctx.guild.id]["jugadores"]
    random.shuffle(jugadores)
    mitad = len(jugadores) // 2
    equipo1 = jugadores[:mitad]
    equipo2 = jugadores[mitad:]
    msg = "**🔁 NUEVA ORGANIZACIÓN DE EQUIPOS 🔁**\n\n"
    msg += "**Equipo 1:**\n" + "\n".join([p.mention for p in equipo1]) + "\n\n"
    msg += "**Equipo 2:**\n" + "\n".join([p.mention for p in equipo2])
    await ctx.send(msg)

@bot.command()
async def finalizar(ctx):
    await ctx.message.delete()
    if ctx.guild.id in sesiones:
        del sesiones[ctx.guild.id]
        await ctx.send("⚠️ **La sesión ha finalizado. Gracias por participar.**")
    else:
        await ctx.send("❌ No hay ninguna sesión activa para finalizar.")

def main():
    token = os.getenv('DISCORD_TOKEN')
    if not token:
        print("ERROR: No se encontró DISCORD_TOKEN")
        return
    try:
        bot.run(token)
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    main()
