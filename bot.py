import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
import random
from pathlib import Path


load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

DOSSIER_IMAGES = Path(__file__).parent / "images"
EXTENSIONS = {".png", ".jpg", ".jpeg, '.gif", ".webp"}


@bot.event
async def on_ready():
    guild = discord.Object(id=584088635251359744) # Remplace par l'ID de ton serveur
    bot.tree.copy_global_to(guild=guild)
    await bot.tree.sync(guild=guild)
    print(f"Commandes synchronisées instantanément pour {bot.user}")


@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong ! ({round(bot.latency * 1000)} ms)")


@bot.tree.command(name="bonjour", description="Dis bonjour au bot")
async def bonjour(interaction: discord.Interaction):
    response = f"Salut {interaction.user.mention} !"

    await interaction.response.send_message(response)
    print(f"[/bonjour] {interaction.user} : {response}")


@bot.tree.command(name="cv", description="Demande comment ça va")
async def cv(interaction: discord.Interaction):

    responses = [
        f"Oui je vais bien {interaction.user.mention}, merci !",
        "Non",
        "Ça allait, jusqu'à ce que tu me poses la question.",
        "Je suis un bot, mais c'est gentil de demander.",
        f"Mieux depuis que tu es là, {interaction.user.mention} ❤️",
        "Tous mes systèmes sont opérationnels. Mon moral, lui, renvoie une erreur 404.",
        "Comme un mardi.",
        "Je tourne 24h/24 sans être payé, à ton avis ?",
        "Ça va, mais mon développeur code à 3h du matin, donc je reste prudent.",
        f"Pourquoi, {interaction.user.mention} ? Qu'est-ce que tu as cassé ?",
        "Physiquement, je n'existe pas. Mentalement, pareil.",
        "Je vais bien, merci. Cette réponse a été choisie au hasard.",
        "Demande à mon CPU, il est en train de transpirer.",
        "Oui. Enfin non. Enfin, ça dépend du `random`.",
        "On fait aller, un bug après l'autre.",
    ]

    response = random.choice(responses)

    await interaction.response.send_message(response)
    print(f"[/cv] {interaction.user} : {response}")

@bot.tree.command(name="images", description="Affiche une image")
async def img(interaction: discord.Interaction):
    images=[]
    if DOSSIER_IMAGES.is_dir:
        images = [f for f in DOSSIER_IMAGES.iterdir() if f.suffix.lower() in EXTENSIONS]

    if not images:
        await interaction.response.send_message("Je n'ai aucune image pour l'instant.", ephemeral=True)
        print(f"[/img] {interaction.user} : aucune image trouvée")
        return

    image = random.choice(images)

    await interaction.response.defer()
    await interaction.followup.send(file=discord.File(image))
    print(f"[/img] {interaction.user} : {image.name}")

bot.run(TOKEN)
