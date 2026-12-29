# Discord Bot

Un petit bot Discord en Python, basé sur [discord.py](https://discordpy.readthedocs.io/).

## Commandes

| Commande | Description |
| --- | --- |
| `/bonjour` | Le bot te salue |
| `/cv` | Demande au bot comment ça va (réponse aléatoire) |
| `!ping` | Affiche la latence du bot |

## Installation

Prérequis : Python 3 (développé avec la version 3.14) et une application créée sur le [portail développeur Discord](https://discord.com/developers/applications).

Les commandes ci-dessous sont pour Windows (PowerShell).

```powershell
git clone https://github.com/toto310805/discord-bot.git
cd discord-bot
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install discord.py python-dotenv
```

## Configuration

1. Sur le portail développeur, dans l'onglet **Bot**, active **Message Content Intent** et récupère le token.
2. Invite le bot sur ton serveur avec les scopes `bot` et `applications.commands`, et la permission d'envoyer des messages.
3. Crée un fichier `.env` à la racine du projet :

   ```env
   DISCORD_TOKEN=ton_token
   ```

   Ne partage jamais ce token. Le fichier `.env` est ignoré par Git.
4. Dans `bot.py`, remplace l'ID présent dans `on_ready` par celui de ton serveur. Les commandes slash ne sont synchronisées que sur ce serveur.

## Lancement

```powershell
python bot.py
```

Le bot est prêt quand le message `Commandes synchronisées instantanément pour …` s'affiche.
