import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Įrašyk savo rolės ID, kurią nori duoti
ROLE_ID = 1581636288824746044


class VerifyView(discord.ui.View):

  def __init__(self):
    super().__init__(timeout=None)

  @discord.ui.button(
      label="Verifikuoti", style=discord.ButtonStyle.success, emoji="✅"
  )
  async def verify_button(
      self, interaction: discord.Interaction, button: discord.ui.Button
  ):
    role = interaction.guild.get_role(ROLE_ID)
    if role:
      await interaction.user.add_roles(role)
      await interaction.response.send_message(
          "Sėkmingai pasitvirtinai! ✅", ephemeral=True
      )
    else:
      await interaction.response.send_message(
          "Rolė nerasta, patikrink ID.", ephemeral=True
      )


@bot.event
async def on_ready():
  print(f'Prisijungta kaip {bot.user}')


@bot.command()
@commands.has_permissions(administrator=True)
async def setup_verify(ctx):
  embed = discord.Embed(
      title='✅ Verifikacija',
      description=(
          'Sveiki atvykę!ZeroX Norėdami matyti visus serverio kanalus,'
          ' paspauskite mygtuką **Verifikuoti** žemiau.'
      ),
      color=0x1D63ED,
  )
  await ctx.send(embed=embed, view=VerifyView())


bot.run('MTU4MTQ3OTcxMjg5MzQzNTkzNg.Gl1huj.xMbT2V72ewttQC1dnr21h9feCxfqV-wiZ7P_Bs')
