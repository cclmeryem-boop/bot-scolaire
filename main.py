# main.py
import os
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
GREET_CHANNEL_ID = int(os.getenv("GREET_CHANNEL_ID", "1407041986170458175"))

intents = discord.Intents.default()
intents.guilds = True
intents.members = True   # enable in Dev Portal

bot = commands.Bot(command_prefix="!", intents=intents)

# ====== IDs YOU PROVIDED ======
CATEGORY_BY_LABEL = {
    "1ere annee": 1408404164870144022,
    "2eme annee": 1408405772693536848,
    "3eme annee": 1408406230396833884,
    "Tronc Commun": 1408407492647587840,
    "1er bac Sciences Expérimentales": 1409645430639300740,
    "1er bac Sciences Maths": 1409646534995218493,
    "1er bac Economie et Gestion": 1409647069571846174,
    "2eme bac PC": 1409560173063704636,
    "2eme bac SVT": 1409567764477120533,
    "2eme bac SMa": 1409568559121830018,
    "2eme bac SMb": 1409569113948553328,
    "2eme bac Science de gestion et comptable": 1409571567381385216,
    "2eme bac Science Economie": 1409577643724247180,
}
ROLE_BY_LABEL = {
    "1ere annee": 1412416948200931341,
    "2eme annee": 1408777038831161485,
    "3eme annee": 1408777098742595655,
    "Tronc Commun": 1412416951644459132,
    "1er bac Sciences Expérimentales": 1412416953162666015,
    "1er bac Sciences Maths": 1412416954714685461,
    "1er bac Economie et Gestion": 1409651380112588873,
    "2eme bac PC": 1412416956862304356,
    "2eme bac SVT": 1409651544567185489,
    "2eme bac SMa": 1412416959290540125,
    "2eme bac SMb": 1412416960775589960,
    "2eme bac Science de gestion et comptable": 1412416962004389981,
    "2eme bac Science Economie": 1412416963845820426,
}
ALL_SCHOOL_ROLE_IDS = set(ROLE_BY_LABEL.values())
LABELS = list(CATEGORY_BY_LABEL.keys())

def greet_channel(guild: discord.Guild):
    ch = guild.get_channel(GREET_CHANNEL_ID)
    if isinstance(ch, discord.TextChannel):
        return ch
    if guild.system_channel and guild.system_channel.permissions_for(guild.me).send_messages:
        return guild.system_channel
    for c in guild.text_channels:
        if c.permissions_for(guild.me).send_messages:
            return c
    return None

async def already_chosen(m: discord.Member) -> bool:
    return any(r.id in ALL_SCHOOL_ROLE_IDS for r in m.roles)

async def open_category_for_role(guild: discord.Guild, role: discord.Role, cat_id: int):
    cat = guild.get_channel(cat_id)
    if not isinstance(cat, discord.CategoryChannel):
        raise RuntimeError(f"ID {cat_id} is not a category.")
    overwrites = cat.overwrites
    overwrites[guild.default_role] = discord.PermissionOverwrite(view_channel=False)
    overwrites[role] = discord.PermissionOverwrite(view_channel=True)
    await cat.edit(overwrites=overwrites, reason="School selection access setup")

class SchoolSelect(discord.ui.Select):
    def __init__(self, uid: int):
        opts = [discord.SelectOption(label=l, value=l) for l in LABELS]
        super().__init__(placeholder="Choisis UNE seule option", min_values=1, max_values=1, options=opts, custom_id="school_select_once")
        self.uid = uid

    async def callback(self, itx: discord.Interaction):
        if itx.user.id != self.uid:
            return await itx.response.send_message("❌ Ce menu n’est pas pour toi.", ephemeral=True)

        member = itx.user if isinstance(itx.user, discord.Member) else await itx.guild.fetch_member(itx.user.id)
        if await already_chosen(member):
            return await itx.response.send_message("⛔ Tu as déjà choisi. Demande à un admin pour changer.", ephemeral=True)

        label = self.values[0]
        role_id = ROLE_BY_LABEL.get(label)
        cat_id = CATEGORY_BY_LABEL.get(label)
        if not role_id or not cat_id:
            return await itx.response.send_message("⚠️ Mauvaise configuration (rôle/catégorie manquants).", ephemeral=True)

        role = itx.guild.get_role(role_id)
        if role is None:
            return await itx.response.send_message("⚠️ Le rôle configuré n'existe pas.", ephemeral=True)

        # Safety: strip other school roles if any
        to_remove = [r for r in member.roles if r.id in ALL_SCHOOL_ROLE_IDS and r.id != role_id]
        try:
            if to_remove:
                await member.remove_roles(*to_remove, reason="School selection exclusivity")
            if role not in member.roles:
                await member.add_roles(role, reason="School selection chosen")
        except discord.Forbidden:
            return await itx.response.send_message("❌ Place le rôle du bot au-dessus des rôles scolaires.", ephemeral=True)

        try:
            await open_category_for_role(itx.guild, role, cat_id)
        except discord.Forbidden:
            return await itx.response.send_message("❌ Il me faut 'Gérer les salons' pour modifier la catégorie.", ephemeral=True)
        except Exception as e:
            return await itx.response.send_message(f"❌ Erreur catégorie: {e}", ephemeral=True)

        await itx.response.send_message(f"✅ **{label}** sélectionné. Accède à <#{cat_id}>.", ephemeral=True)

class SchoolView(discord.ui.View):
    def __init__(self, uid: int):
        super().__init__(timeout=300)
        self.add_item(SchoolSelect(uid))

class StartView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="🎓 Choisir ma catégorie", style=discord.ButtonStyle.primary, emoji="📝", custom_id="school_start_btn")
    async def start(self, itx: discord.Interaction, _btn: discord.ui.Button):
        member = itx.user if isinstance(itx.user, discord.Member) else await itx.guild.fetch_member(itx.user.id)
        if await already_chosen(member):
            return await itx.response.send_message("ℹ️ Tu as déjà une catégorie. Vois avec un admin pour changer.", ephemeral=True)
        emb = discord.Embed(title="🗂️ Sélection de catégorie", description="Choisis **une seule** option ci-dessous.", color=0x2b6cb0)
        await itx.response.send_message(embed=emb, view=SchoolView(member.id), ephemeral=True)

@bot.event
async def on_ready():
    bot.add_view(StartView())
    try:
        await bot.tree.sync()
    except Exception:
        pass
    print(f"✅ Logged in as {bot.user} ({bot.user.id})")

@bot.tree.command(name="post_selector", description="(Admin) Poster le sélecteur dans #presentation")
@app_commands.checks.has_permissions(manage_guild=True)
async def post_selector(itx: discord.Interaction):
    ch = itx.guild.get_channel(GREET_CHANNEL_ID)
    if not isinstance(ch, discord.TextChannel):
        return await itx.response.send_message("⚠️ Je ne trouve pas #presentation.", ephemeral=True)
    emb = discord.Embed(title="🎓 Bienvenue !", description="Clique sur le bouton pour choisir **une seule** catégorie et débloquer l’accès.", color=0x2b6cb0)
    await ch.send(embed=emb, view=StartView())
    await itx.response.send_message("✅ Sélecteur posté.", ephemeral=True)

@bot.tree.command(name="reset_school_choice", description="(Admin) Autoriser un utilisateur à re-choisir")
@app_commands.describe(user="Utilisateur à réinitialiser")
@app_commands.checks.has_permissions(manage_roles=True)
async def reset_choice(itx: discord.Interaction, user: discord.Member):
    to_remove = [r for r in user.roles if r.id in ALL_SCHOOL_ROLE_IDS]
    try:
        if to_remove:
            await user.remove_roles(*to_remove, reason="Reset school selection")
        await itx.response.send_message(f"🔄 {user.mention} peut re-choisir maintenant.", ephemeral=True)
    except discord.Forbidden:
        await itx.response.send_message("❌ Je ne peux pas retirer ces rôles (hiérarchie).", ephemeral=True)

@bot.event
async def on_member_join(member: discord.Member):
    ch = greet_channel(member.guild)
    if not ch:
        return
    try:
        emb = discord.Embed(title="👋 Bienvenue !", description=f"{member.mention}, clique ci-dessous pour choisir **une seule** catégorie.", color=0x2b6cb0)
        await ch.send(embed=emb, view=StartView())
    except Exception:
        pass

if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError("DISCORD_BOT_TOKEN missing")
    bot.run(TOKEN)
