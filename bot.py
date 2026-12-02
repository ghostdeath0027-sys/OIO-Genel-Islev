import discord
import aiohttp
from discord import app_commands
from discord.ext import commands, tasks
import asyncio
import json
import os
import re
import time
import random
import datetime


TOKEN = "YENI_TOKEN_BURAYA"

GUILD_ID = 800660675444604941

OWNER_ID = 1137983475555766312

AKTIF_KANAL_ID = 1332903142832214066
AKTIF_ROL_ID = 922174740364394507
AKTIF_SINIR = 300

AKTIF_YETKILI_ROLLER = [
    922173870822268928,
    1019969751340044328,
    1466936399730180293,
    1471891181968298095,
    1564714266232230079,
    1550246440851476550,
    1126603201072873682,
]
AKTIF_DOSYA = "aktif.json"

MESAI_ROL_ID = 1091082089794916352
MESAI_YONETICI_ROL_ID = 1261812259852910622
MESAI_KOMUT_KANAL_ID = 1563477762168193096
MESAI_LOG_KANAL_ID = 1576536949462667334
MESAI_GOR_ROLLERI = [
    1261812259852910622,
    1020669484438147072,
    1091753153633976320,
    1572548332142723213,
]
MESAI_ARALIK = 600
MESAI_CEVAP_SURESI = 30
MESAI_DOSYA = "mesai.json"

CHANNEL_ROLES = {
    1529858230694711296: 1261812259852910622,
    1562863015634800640: 976540354671161404
}

DATA_FILE = "suggestions.json"


SISTEM_KATEGORI_ID = 1332899221556301877

WL_DOSYA = "whitelist.json"
AYAR_DOSYA = "ayarlar.json"
CEKILIS_DOSYA = "cekilis.json"

SISTEMLER = {
    "oneri": "Öneri",
    "aktif": "Aktiflik",
    "mesai": "Mesai",
    "etiket": "Etiket",
    "caps": "Caps",
    "cekilis": "Çekiliş",
    "bot_cevap": "Bot Cevabı",
}

KAPSAMLAR = {
    "caps": "Caps",
    "etiket": "Etiket",
    "bot_yonet": "Botu Yönetme",
    "wl_gorevlisi": "Whitelist Görevlisi",
}

KISITLI_KAPSAMLAR = {"bot_yonet", "wl_gorevlisi"}

ETIKET_KORUNAN_ROLLER = [
    922173870822268928,
    1019969751340044328,
    1466936399730180293,
    1471891181968298095,
    1550246440851476550,
    1564714266232230079,
    1126603201072873682,
    1473771505811980431,
]
ETIKET_UST_ROLLER_DAHIL = False
ETIKET_UST_MUAF = False

ETIKET_MUAF_ROLLER = [
    1009197783175143424,
    1549115221866455150,
    1261812259852910622,
    1091082089794916352,
    1429531702195388437,
    922173870822268928,
    1546157137921572958,
    1466936560753840253,
    1477326736952659969,
    1090240855803175015,
    1567617296460030123,
    1471891181968298095,
    1466936399730180293,
    1231017681755574374,
    1019969751340044328,
    1550246440851476550,
    1567230840897798266,
    1557145786150813747,
    1575651124495781898,
    1567616803163869306,
    1567616807916015616,
    1564714266232230079,
    1126603201072873682,
    1473771505811980431,
]

ETIKET_LISTE_ROLLERI = [
    1091082089794916352,
    1261812259852910622,
]

ETIKET_DOSYA = "etiket_veri.json"

ETIKET_UYARI_METNI = (
    "Meclis Kurulu ve üstü kişileri gereksiz etiketlemeyin, "
    "isminiz uyarı listesine eklendi."
)

CAPS_MUAF_ROLLER = [
    1090240855803175015,
    1009197783175143424,
    1549115221866455150,
    1261812259852910622,
    1429531702195388437,
    1231017681755574374,
    1019969751340044328,
    922173870822268928,
    1466936560753840253,
    1477326736952659969,
    1550246440851476550,
    1575651124495781898,
    1567617296460030123,
    1471891181968298095,
    1466936399730180293,
    1567616807916015616,
    1567616803163869306,
    1567230840897798266,
    1557145786150813747,
]

CAPS_EN_AZ_BUYUK_HARF = 3
CAPS_ORAN = 0.7

CAPS_UYARI_METNI = (
    "Bir daha caps(büyük harf) kullanmayınız, "
    "isminiz uyarı listesine eklendi."
)


intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.messages = True

bot = commands.Bot(command_prefix="!", intents=intents)

oneri_verileri = {}
views_registered = False
slash_yuklendi = False


def verileri_yukle():
    global oneri_verileri

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as dosya:
                oneri_verileri = json.load(dosya)
        except (json.JSONDecodeError, OSError):
            oneri_verileri = {}
    else:
        oneri_verileri = {}


def verileri_kaydet():
    with open(DATA_FILE, "w", encoding="utf-8") as dosya:
        json.dump(oneri_verileri, dosya, ensure_ascii=False, indent=4)


verileri_yukle()


def v2_mesaj(metin, renk=None):
    view = discord.ui.LayoutView()
    view.add_item(
        discord.ui.Container(
            discord.ui.TextDisplay(metin),
            accent_colour=renk or discord.Color.blurple()
        )
    )
    return view


def json_yukle(dosya, varsayilan):
    try:
        with open(dosya, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return varsayilan


def json_kaydet(dosya, veri):
    try:
        with open(dosya, "w", encoding="utf-8") as f:
            json.dump(veri, f, ensure_ascii=False, indent=4)
    except OSError:
        pass


ayarlar = {}
_ayar_dosyasi = json_yukle(AYAR_DOSYA, {})
if isinstance(_ayar_dosyasi, dict):
    ayarlar.update(_ayar_dosyasi)

wl_veri = {"uyeler": {}, "roller": {}}
_wl_dosyasi = json_yukle(WL_DOSYA, {})
if isinstance(_wl_dosyasi, dict):
    wl_veri["uyeler"].update(_wl_dosyasi.get("uyeler", {}))
    wl_veri["roller"].update(_wl_dosyasi.get("roller", {}))

cekilis_veri = {}
_cekilis_dosyasi = json_yukle(CEKILIS_DOSYA, {})
if isinstance(_cekilis_dosyasi, dict):
    cekilis_veri.update(_cekilis_dosyasi)


def ayar_acik(ad):
    return bool(ayarlar.get(ad, True))


def ayar_degistir(ad):
    ayarlar[ad] = not ayar_acik(ad)
    json_kaydet(AYAR_DOSYA, ayarlar)
    return ayarlar[ad]


def wl_kaydet():
    json_kaydet(WL_DOSYA, wl_veri)


def cekilis_kaydet():
    json_kaydet(CEKILIS_DOSYA, cekilis_veri)


def wl_kapsamlar(uye):
    kapsam = set(wl_veri["uyeler"].get(str(uye.id), []))

    for rol in getattr(uye, "roles", []):
        kapsam.update(wl_veri["roller"].get(str(rol.id), []))

    return kapsam


def wl_var(uye, kapsam):
    return kapsam in wl_kapsamlar(uye)


async def sahip_mi(uye):
    return uye.id == OWNER_ID or await bot.is_owner(uye)


async def wl_yetkili_mi(uye):
    return await sahip_mi(uye) or "wl_gorevlisi" in wl_kapsamlar(uye)


async def bot_yonetici_mi(uye):
    return await sahip_mi(uye) or "bot_yonet" in wl_kapsamlar(uye)


def kapsam_yaz(liste):
    yazi = ", ".join(KAPSAMLAR[k] for k in KAPSAMLAR if k in liste)
    return yazi or "Kapsam yok"


def satirlari_kes(satirlar, limit):
    cikti = []
    uzunluk = 0

    for satir in satirlar:
        if uzunluk + len(satir) + 1 > limit:
            cikti.append("...")
            break

        cikti.append(satir)
        uzunluk += len(satir) + 1

    return "\n".join(cikti)


def sure_coz(metin):
    metin = metin.strip().lower().replace(" ", "")

    if not re.fullmatch(r"(?:\d+(?:sn|dk|sa|gün|g|s|m|h|d))+", metin):
        return None

    carpan = {
        "sn": 1, "s": 1,
        "dk": 60, "m": 60,
        "sa": 3600, "h": 3600,
        "gün": 86400, "g": 86400, "d": 86400,
    }

    return sum(
        int(sayi) * carpan[birim]
        for sayi, birim in re.findall(r"(\d+)(sn|dk|sa|gün|g|s|m|h|d)", metin)
    )


async def sonuc_bildir(interaction, oneri, onaylandi):
    thread_id = oneri.get("thread_id")

    if not thread_id:
        return

    thread = None

    if interaction.guild:
        thread = interaction.guild.get_thread(int(thread_id))

    if thread is None:
        try:
            thread = await bot.fetch_channel(int(thread_id))
        except discord.HTTPException:
            return

    if onaylandi:
        baslik = "## ✅ Öneri Onaylandı"
        sonuc = "onaylandı"
        renk = discord.Color.green()
    else:
        baslik = "## ❌ Öneri Reddedildi"
        sonuc = "reddedildi"
        renk = discord.Color.red()

    view = discord.ui.LayoutView()
    view.add_item(
        discord.ui.Container(
            discord.ui.TextDisplay(baslik),
            discord.ui.TextDisplay(
                f"<@{oneri['author_id']}> önerin "
                f"<@{interaction.user.id}> tarafından **{sonuc}**."
            ),
            accent_colour=renk
        )
    )

    try:
        await thread.send(
            view=view,
            allowed_mentions=discord.AllowedMentions(
                users=[discord.Object(id=int(oneri["author_id"]))]
            )
        )
    except discord.HTTPException:
        pass


class OneriButton(discord.ui.Button):

    def __init__(self, oneri_id, action, label, style, disabled=False):
        self.oneri_id = str(oneri_id)
        self.action = action

        super().__init__(
            label=label,
            style=style,
            disabled=disabled,
            custom_id=f"oneri:{action}:{oneri_id}"
        )

    async def callback(self, interaction: discord.Interaction):

        oneri = oneri_verileri.get(self.oneri_id)

        if not oneri:
            await interaction.response.send_message(
                "Bu öneri bulunamadı.",
                ephemeral=True
            )
            return

        if oneri["status"] != "pending":
            await interaction.response.send_message(
                "Bu öneri artık işlemde değil.",
                ephemeral=True
            )
            return


        if self.action in ["up", "down"]:

            oylar = oneri.setdefault("votes", {"up": [], "down": []})

            kullanici_id = str(interaction.user.id)
            secilen_oy = oylar[self.action]
            diger_oy = "down" if self.action == "up" else "up"

            if kullanici_id in secilen_oy:
                secilen_oy.remove(kullanici_id)
            else:
                if kullanici_id in oylar[diger_oy]:
                    oylar[diger_oy].remove(kullanici_id)
                secilen_oy.append(kullanici_id)

            verileri_kaydet()

            await interaction.response.edit_message(
                view=OneriView(self.oneri_id)
            )
            return


        kanal_id = int(oneri["channel_id"])
        yetkili_rol_id = CHANNEL_ROLES.get(kanal_id)

        if not yetkili_rol_id:
            await interaction.response.send_message(
                "Bu öneri kanalının yetkili rolü bulunamadı.",
                ephemeral=True
            )
            return

        kullanici_rolleri = getattr(interaction.user, "roles", [])

        yetkili_mi = any(
            rol.id == yetkili_rol_id for rol in kullanici_rolleri
        )

        if not yetkili_mi:
            await interaction.response.send_message(
                "Bu işlem için yetkin yok.",
                ephemeral=True
            )
            return


        if self.action == "approve":
            oneri["status"] = "approved"
        elif self.action == "reject":
            oneri["status"] = "rejected"

        verileri_kaydet()

        await interaction.response.edit_message(
            view=OneriView(self.oneri_id)
        )

        await sonuc_bildir(
            interaction,
            oneri,
            self.action == "approve"
        )


class OneriView(discord.ui.LayoutView):

    def __init__(self, oneri_id):
        super().__init__(timeout=None)

        oneri_id = str(oneri_id)
        oneri = oneri_verileri[oneri_id]

        durum = oneri["status"]

        if durum == "pending":
            durum_yazisi = "🟡 Beklemede"
            renk = discord.Color.blurple()
        elif durum == "approved":
            durum_yazisi = "🟢 Onaylandı"
            renk = discord.Color.green()
        else:
            durum_yazisi = "🔴 Reddedildi"
            renk = discord.Color.red()

        oylar = oneri.setdefault("votes", {"up": [], "down": []})
        disabled = durum != "pending"

        icerik = oneri["content"]
        if len(icerik) > 3000:
            icerik = icerik[:3000] + "..."

        ust_metin = discord.ui.TextDisplay(
            f"**Öneri sahibi:** <@{oneri['author_id']}>\n\n{icerik}"
        )

        if oneri.get("author_avatar"):
            govde = discord.ui.Section(
                ust_metin,
                accessory=discord.ui.Thumbnail(oneri["author_avatar"])
            )
        else:
            govde = ust_metin

        butonlar = discord.ui.ActionRow(
            OneriButton(oneri_id, "up", "Mantıklı",
                        discord.ButtonStyle.success, disabled),
            OneriButton(oneri_id, "down", "Mantıksız",
                        discord.ButtonStyle.danger, disabled),
            OneriButton(oneri_id, "approve", "Onayla",
                        discord.ButtonStyle.success, disabled),
            OneriButton(oneri_id, "reject", "Reddet",
                        discord.ButtonStyle.danger, disabled),
        )

        kutu = discord.ui.Container(
            discord.ui.TextDisplay("## 💡 Yeni Öneri"),
            govde,
            discord.ui.Separator(),
            discord.ui.TextDisplay(
                f"**Durum:** {durum_yazisi}\n"
                f"👍 Mantıklı: **{len(oylar['up'])}**  •  "
                f"👎 Mantıksız: **{len(oylar['down'])}**"
            ),
            discord.ui.Separator(),
            butonlar,
            discord.ui.TextDisplay(f"-# Öneri ID: {oneri_id}"),
            accent_colour=renk
        )

        yetkili_rol_id = CHANNEL_ROLES.get(int(oneri["channel_id"]))
        if yetkili_rol_id:
            self.add_item(
                discord.ui.TextDisplay(f"||<@&{yetkili_rol_id}>||")
            )

        self.add_item(kutu)


@bot.event
async def on_ready():
    global views_registered, slash_yuklendi

    if not views_registered:
        for oneri_id in oneri_verileri.keys():
            bot.add_view(OneriView(oneri_id))

        bot.add_view(MesaiPanelView())
        bot.add_view(WlPanelView())

        for uid, k in mesai_verisi["kullanicilar"].items():
            if k.get("hatirlatici"):
                bot.add_view(HbView(uid))

        for gid, c in cekilis_veri.items():
            if not c.get("bitti"):
                bot.add_view(CekilisView(gid))

        views_registered = True

    if not mesai_dongusu.is_running():
        mesai_dongusu.start()

    if not cekilis_dongusu.is_running():
        cekilis_dongusu.start()

    if not slash_yuklendi:
        slash_yuklendi = True

        try:
            sunucu = discord.Object(id=GUILD_ID)
            bot.tree.copy_global_to(guild=sunucu)
            komutlar = await bot.tree.sync(guild=sunucu)
            print(f"Slash komutları yüklendi: {len(komutlar)}")
        except discord.HTTPException as hata:
            print(f"Slash komutları yüklenemedi: {hata}")

    print(f"Bot aktif: {bot.user}")


@bot.event
async def on_message(message):

    if message.author.bot:
        return

    await bot.process_commands(message)

    if message.content.startswith("!"):
        return

    bot_etiketleri = (f"<@{bot.user.id}>", f"<@!{bot.user.id}>")

    if any(etiket in message.content for etiket in bot_etiketleri):
        sahip = f"<@{OWNER_ID}>" if OWNER_ID else "**@ghost_0.0.1**"

        if not ayar_acik("bot_cevap"):
            return

        try:
            await message.reply(
                view=v2_mesaj(
                    f"Benimle alakalı bir sorunuz veya sorununuz varsa "
                    f"kurucum {sahip}'a gidebilirsiniz."
                ),
                mention_author=False,
                allowed_mentions=discord.AllowedMentions.none(),
                delete_after=10
            )
        except discord.HTTPException:
            pass

        return

    if message.guild is None:
        return

    if message.guild.id != GUILD_ID:
        return

    if not ayar_acik("oneri"):
        return

    if message.channel.id not in CHANNEL_ROLES:
        return

    yetkili_rol_id = CHANNEL_ROLES[message.channel.id]

    oneri_id = str(message.id)

    oneri_verileri[oneri_id] = {
        "guild_id": message.guild.id,
        "channel_id": message.channel.id,
        "message_id": None,
        "author_id": message.author.id,
        "author_name": message.author.display_name,
        "author_avatar": (
            message.author.display_avatar.url
            if message.author.display_avatar
            else None
        ),
        "content": message.content,
        "status": "pending",
        "votes": {"up": [], "down": []},
        "thread_id": None
    }

    try:
        oneri_mesaji = await message.channel.send(
            view=OneriView(oneri_id),
            allowed_mentions=discord.AllowedMentions(
                roles=[discord.Object(id=yetkili_rol_id)]
            )
        )

        oneri_verileri[oneri_id]["message_id"] = oneri_mesaji.id
        verileri_kaydet()


        try:
            thread = await oneri_mesaji.create_thread(
                name=f"Öneri - {message.author.display_name}"[:100]
            )

            oneri_verileri[oneri_id]["thread_id"] = thread.id

            await thread.send(
                view=v2_mesaj(
                    "💬 **Bu öneri hakkında burada konuşabilirsiniz!**"
                )
            )

            verileri_kaydet()

        except discord.HTTPException:
            pass

        try:
            await message.delete()
        except discord.HTTPException:
            pass

    except discord.HTTPException:
        oneri_verileri.pop(oneri_id, None)
        verileri_kaydet()


def aktif_son_oku():
    try:
        with open(AKTIF_DOSYA, "r", encoding="utf-8") as dosya:
            return float(json.load(dosya).get("son", 0))
    except (OSError, ValueError, json.JSONDecodeError, AttributeError):
        return 0.0


def aktif_son_yaz(zaman):
    try:
        with open(AKTIF_DOSYA, "w", encoding="utf-8") as dosya:
            json.dump({"son": zaman}, dosya)
    except OSError:
        pass


@bot.command(name="aktif")
@commands.guild_only()
async def aktif(ctx):

    if ctx.channel.id != AKTIF_KANAL_ID:
        return

    if not ayar_acik("aktif"):
        try:
            await ctx.message.delete()
        except discord.HTTPException:
            pass

        await ctx.send(view=v2_mesaj("Bu sistem şu an kapalı."), delete_after=5)
        return

    yetkili_mi = any(
        rol.id in AKTIF_YETKILI_ROLLER for rol in ctx.author.roles
    )

    if not yetkili_mi and not await bot.is_owner(ctx.author):

        try:
            await ctx.message.delete()
        except discord.HTTPException:
            pass

        await ctx.send(view=v2_mesaj("Bu komutu kullanma yetkin yok."), delete_after=5)
        return

    simdi = time.time()

    if simdi - aktif_son_oku() < AKTIF_SINIR:

        try:
            await ctx.message.delete()
        except discord.HTTPException:
            pass

        await ctx.send(view=v2_mesaj("**5 Dakika sınır vardır!**"), delete_after=5)
        return

    aktif_son_yaz(simdi)

    try:
        await ctx.message.delete()
    except discord.HTTPException:
        pass

    metin = (
        "Değerli Personellerimiz aktifliğiniz Üst Mertebeler tarafından "
        "denetlenmektedir. Müsait olan tüm personel ve yetkililer Oyuna.\n\n"
        "[OİO | Roblox Oyunu]"
        "(https://www.roblox.com/tr/games/6685405568/Ottoman-Army)\n\n"
        f"-# Duyuruyu Atan: {ctx.author.mention}\n\n"
        f"<@&{AKTIF_ROL_ID}>\n\n"
        f"-# Aktiflik çağrısı atmak için bu kanala !aktif yazın"
    )

    view = discord.ui.LayoutView()
    view.add_item(
        discord.ui.Container(
            discord.ui.TextDisplay(metin),
            accent_colour=discord.Color.gold()
        )
    )

    try:
        await ctx.send(
            view=view,
            allowed_mentions=discord.AllowedMentions(
                roles=[discord.Object(id=AKTIF_ROL_ID)]
            )
        )
    except discord.HTTPException:
        aktif_son_yaz(0)


mesai_verisi = {
    "sistem": {"aktif": False, "kanal_id": None, "panel_id": None},
    "kullanicilar": {}
}


def mesai_yukle():
    try:
        with open(MESAI_DOSYA, "r", encoding="utf-8") as dosya:
            veri = json.load(dosya)

        mesai_verisi["sistem"].update(veri.get("sistem", {}))
        mesai_verisi["kullanicilar"] = veri.get("kullanicilar", {})
    except (OSError, json.JSONDecodeError, AttributeError):
        pass


def mesai_kaydet():
    try:
        with open(MESAI_DOSYA, "w", encoding="utf-8") as dosya:
            json.dump(mesai_verisi, dosya, ensure_ascii=False, indent=4)
    except OSError:
        pass


mesai_yukle()


def sure_yaz(saniye):
    saniye = int(max(0, saniye))
    saat, kalan = divmod(saniye, 3600)
    dakika, sn = divmod(kalan, 60)

    parcalar = []
    if saat:
        parcalar.append(f"{saat} saat")
    if dakika:
        parcalar.append(f"{dakika} dk")
    if sn or not parcalar:
        parcalar.append(f"{sn} sn")

    return " ".join(parcalar)


def zaman_yaz(zaman):
    return f"<t:{int(zaman)}:T>"


def mesai_kisi(uid):
    return mesai_verisi["kullanicilar"].setdefault(
        str(uid),
        {"toplam": 0, "baslangic": None, "sonraki": 0, "hatirlatici": None}
    )


def mesai_baslat_durum(uid, simdi):
    k = mesai_kisi(uid)

    if k.get("baslangic"):
        return False

    k["baslangic"] = simdi
    k["sonraki"] = simdi + MESAI_ARALIK
    k["hatirlatici"] = None
    mesai_kaydet()
    return True


def mesai_bitir_durum(uid, zaman):
    k = mesai_verisi["kullanicilar"].get(str(uid))

    if not k or not k.get("baslangic"):
        return None

    sure = max(0, zaman - k["baslangic"])
    k["toplam"] = k.get("toplam", 0) + sure
    k["baslangic"] = None
    eski_hb = k.get("hatirlatici")
    k["hatirlatici"] = None
    mesai_kaydet()
    return sure, eski_hb


def mesai_hb_bas_durum(uid, simdi):
    k = mesai_verisi["kullanicilar"].get(str(uid))

    if not k or not k.get("baslangic"):
        return None

    hb = k.get("hatirlatici")

    if not hb or simdi >= hb["bitis"]:
        return None

    k["hatirlatici"] = None

    gecen = simdi - k["baslangic"]
    k["sonraki"] = k["baslangic"] + MESAI_ARALIK * (int(gecen // MESAI_ARALIK) + 1)
    mesai_kaydet()
    return hb


async def kanal_getir(kanal_id):
    if not kanal_id:
        return None

    kanal = bot.get_channel(int(kanal_id))

    if kanal is None:
        try:
            kanal = await bot.fetch_channel(int(kanal_id))
        except discord.HTTPException:
            return None

    return kanal


async def mesaj_sil(kanal_id, mesaj_id):
    if not kanal_id or not mesaj_id:
        return

    kanal = await kanal_getir(kanal_id)

    if kanal is None:
        return

    try:
        await kanal.get_partial_message(int(mesaj_id)).delete()
    except (discord.HTTPException, AttributeError):
        pass


kullanici_adlari = {}


async def kullanici_adi(uid):
    uid = int(uid)
    kullanici = bot.get_user(uid)

    if kullanici is not None:
        return kullanici.name

    if uid in kullanici_adlari:
        return kullanici_adlari[uid]

    try:
        kullanici = await bot.fetch_user(uid)
    except discord.HTTPException:
        return None

    kullanici_adlari[uid] = kullanici.name
    return kullanici.name


async def kullanici_adlarini_ekle(metin):
    for uid in set(re.findall(r"<@(\d+)>", metin)):
        ad = await kullanici_adi(uid)

        if ad:
            metin = metin.replace(f"<@{uid}>", f"<@{uid}> (@{ad})")

    return metin


async def mesai_log(metin, renk):
    kanal = await kanal_getir(MESAI_LOG_KANAL_ID)

    if kanal is None:
        return

    metin = await kullanici_adlarini_ekle(metin)

    try:
        await kanal.send(
            view=v2_mesaj(metin, renk),
            allowed_mentions=discord.AllowedMentions.none()
        )
    except discord.HTTPException:
        pass


async def mesai_dm_gonder(uid, metin):
    try:
        kullanici = bot.get_user(int(uid))

        if kullanici is None:
            kullanici = await bot.fetch_user(int(uid))
    except discord.HTTPException:
        return

    try:
        await kullanici.send(view=v2_mesaj(metin, discord.Color.red()))
    except discord.Forbidden:
        return
    except discord.HTTPException:
        try:
            await kullanici.send(metin)
        except discord.HTTPException:
            pass


async def mesai_yonetici_mi(uye):
    if await bot.is_owner(uye):
        return True

    return any(
        rol.id == MESAI_YONETICI_ROL_ID
        for rol in getattr(uye, "roles", [])
    )


async def mesai_gor_yetkili_mi(uye):
    if await bot.is_owner(uye):
        return True

    return any(
        rol.id in MESAI_GOR_ROLLERI
        for rol in getattr(uye, "roles", [])
    )


async def mesai_butonu_yetkili_mi(uye):
    if await bot.is_owner(uye):
        return True

    return any(
        rol.id == MESAI_ROL_ID
        for rol in getattr(uye, "roles", [])
    )


async def gizli_yanit(interaction, metin):
    await interaction.response.send_message(
        view=v2_mesaj(metin),
        ephemeral=True
    )


class MesaiButton(discord.ui.Button):

    def __init__(self, action, label, style):
        self.action = action

        super().__init__(
            label=label,
            style=style,
            custom_id=f"mesai:{action}"
        )

    async def callback(self, interaction: discord.Interaction):

        sistem = mesai_verisi["sistem"]

        if not sistem.get("aktif"):
            await gizli_yanit(interaction, "Mesai sistemi şu an kapalı.")
            return

        if not await mesai_butonu_yetkili_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok.")
            return

        uid = interaction.user.id
        simdi = time.time()

        if self.action == "basla":

            if not ayar_acik("mesai"):
                await gizli_yanit(
                    interaction,
                    "Mesai sistemi yönetici tarafından kapatıldı."
                )
                return

            if not mesai_baslat_durum(uid, simdi):
                await gizli_yanit(interaction, "Zaten mesaidesin.")
                return

            await gizli_yanit(
                interaction,
                f"Mesaiye başladın.\n**Saat:** {zaman_yaz(simdi)}"
            )

            await mesai_log(
                f"<@{uid}> mesaiyi başlattı\n**Saat:** {zaman_yaz(simdi)}",
                discord.Color.green()
            )
            return

        sonuc = mesai_bitir_durum(uid, simdi)

        if not sonuc:
            await gizli_yanit(interaction, "Şu an aktif bir mesain yok.")
            return

        sure, hb = sonuc

        await gizli_yanit(
            interaction,
            f"Mesain bitti.\n**Süre:** {sure_yaz(sure)}"
        )

        if hb and hb.get("mesaj_id"):
            await mesaj_sil(sistem.get("kanal_id"), hb["mesaj_id"])

        await mesai_log(
            f"<@{uid}> mesaisini bitirdi\n"
            f"**Saat:** {zaman_yaz(simdi)}\n"
            f"**Süre:** {sure_yaz(sure)}",
            discord.Color.blurple()
        )


class MesaiPanelView(discord.ui.LayoutView):

    def __init__(self):
        super().__init__(timeout=None)

        butonlar = discord.ui.ActionRow(
            MesaiButton("basla", "Mesaiye Başla", discord.ButtonStyle.success),
            MesaiButton("bitir", "Mesaiyi Bitir", discord.ButtonStyle.danger),
        )

        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay("## Mesai Sistemi"),
                discord.ui.TextDisplay(
                    "Mesaiye başlamak için **Mesaiye Başla**, "
                    "bitirmek için **Mesaiyi Bitir** butonuna bas.\n\n"
                    "Mesai sırasında her 10 dakikada bir hatırlatıcı gelir. "
                    "30 saniye içinde **Hâlâ buradayım!** butonuna "
                    "basmazsan mesain durdurulur."
                ),
                discord.ui.Separator(),
                butonlar,
                accent_colour=discord.Color.blurple()
            )
        )


class HbButton(discord.ui.Button):

    def __init__(self, uid):
        self.uid = int(uid)

        super().__init__(
            label="Hâlâ buradayım!",
            style=discord.ButtonStyle.success,
            custom_id=f"mesai:hb:{uid}"
        )

    async def callback(self, interaction: discord.Interaction):

        if interaction.user.id != self.uid:
            await gizli_yanit(interaction, "Bu buton sana ait değil.")
            return

        simdi = time.time()
        hb = mesai_hb_bas_durum(self.uid, simdi)

        if hb is None:
            await gizli_yanit(
                interaction,
                "Bu hatırlatıcının süresi doldu."
            )
            return

        await interaction.response.defer()

        try:
            await interaction.message.delete()
        except discord.HTTPException:
            pass

        await mesai_log(
            f"<@{self.uid}> hatırlatıcıya bastı, mesaisi devam ediyor\n"
            f"**Saat:** {zaman_yaz(simdi)}",
            discord.Color.blue()
        )


class HbView(discord.ui.LayoutView):

    def __init__(self, uid, bitis=None):
        super().__init__(timeout=None)

        if bitis:
            metin = (
                f"<@{uid}> hâlâ mesaide misin?\n"
                f"**{MESAI_CEVAP_SURESI} saniye** içinde butona basmazsan "
                f"mesain durdurulur."
            )
        else:
            metin = f"<@{uid}> mesai hatırlatıcısı"

        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay("## Mesai Hatırlatıcısı"),
                discord.ui.TextDisplay(metin),
                discord.ui.ActionRow(HbButton(uid)),
                accent_colour=discord.Color.orange()
            )
        )


arka_plan_gorevleri = set()


async def mesai_zaman_asimi_bekle(uid, hb, kanal_id):
    try:
        await asyncio.sleep(max(0, hb["bitis"] - time.time()) + 1)

        k = mesai_verisi["kullanicilar"].get(uid)

        if k and k.get("hatirlatici") is hb:
            await mesai_zaman_asimi(uid, kanal_id)
    except Exception as hata:
        print(f"Mesai zamanlayıcı hatası: {hata}")


async def hatirlatici_gonder(uid, kanal_id):
    k = mesai_verisi["kullanicilar"].get(uid)

    if not k or not k.get("hatirlatici"):
        return

    hb = k["hatirlatici"]
    kanal = await kanal_getir(kanal_id)
    mesaj = None

    if kanal is not None:
        try:
            mesaj = await kanal.send(
                view=HbView(uid, hb["bitis"]),
                allowed_mentions=discord.AllowedMentions(
                    users=[discord.Object(id=int(uid))]
                )
            )
        except discord.HTTPException:
            mesaj = None

    k = mesai_verisi["kullanicilar"].get(uid)

    if not k or not k.get("baslangic") or k.get("hatirlatici") is not hb:
        if mesaj is not None:
            try:
                await mesaj.delete()
            except discord.HTTPException:
                pass
        return

    if mesaj is None:
        k["hatirlatici"] = None
        k["sonraki"] = time.time() + 60
        mesai_kaydet()
        return

    hb["mesaj_id"] = mesaj.id
    mesai_kaydet()

    gorev = asyncio.create_task(mesai_zaman_asimi_bekle(uid, hb, kanal_id))
    arka_plan_gorevleri.add(gorev)
    gorev.add_done_callback(arka_plan_gorevleri.discard)


async def mesai_zaman_asimi(uid, kanal_id):
    k = mesai_verisi["kullanicilar"].get(uid)

    if not k or not k.get("baslangic"):
        return

    hb = k.get("hatirlatici")

    if not hb or time.time() < hb["bitis"]:
        return

    sonuc = mesai_bitir_durum(uid, hb["bitis"])

    if not sonuc:
        return

    sure, _ = sonuc

    await mesaj_sil(kanal_id, hb.get("mesaj_id"))

    await mesai_log(
        f"<@{uid}> hatırlatıcıya basmadığı için mesaisi durduruldu\n"
        f"**Saat:** {zaman_yaz(hb['bitis'])}\n"
        f"**Süre:** {sure_yaz(sure)}",
        discord.Color.red()
    )

    await mesai_dm_gonder(
        uid,
        "Hatırlatıcıya basmadığın için mesain durduruldu.\n"
        f"**Süre:** {sure_yaz(sure)}\n"
        f"Yeniden başlamak için <#{kanal_id}> kanalındaki panelden "
        "**Mesaiye Başla** butonuna basabilirsin."
    )


async def mesai_kontrol():
    sistem = mesai_verisi["sistem"]

    if not sistem.get("aktif"):
        return

    kanal_id = sistem.get("kanal_id")
    simdi = time.time()

    hatirlatilacak = []
    durdurulacak = []

    for uid, k in list(mesai_verisi["kullanicilar"].items()):

        if not k.get("baslangic"):
            continue

        hb = k.get("hatirlatici")

        if hb:
            if simdi >= hb["bitis"]:
                durdurulacak.append(uid)

        elif simdi >= k.get("sonraki", 0):
            k["hatirlatici"] = {
                "mesaj_id": None,
                "bitis": simdi + MESAI_CEVAP_SURESI
            }
            hatirlatilacak.append(uid)

    if hatirlatilacak:
        mesai_kaydet()

    for uid in durdurulacak:
        await mesai_zaman_asimi(uid, kanal_id)

    for uid in hatirlatilacak:
        await hatirlatici_gonder(uid, kanal_id)


@tasks.loop(seconds=2)
async def mesai_dongusu():
    try:
        await mesai_kontrol()
    except Exception as hata:
        print(f"Mesai döngüsü hatası: {hata}")


async def kanal_kontrol(interaction):
    if interaction.channel_id != MESAI_KOMUT_KANAL_ID:
        await gizli_yanit(
            interaction,
            f"Bu komut sadece <#{MESAI_KOMUT_KANAL_ID}> kanalında kullanılabilir."
        )
        return False

    return True


@bot.tree.command(
    name="mesai-sistem-baslat",
    description="Mesai panelini bu kanala gönderir"
)
@app_commands.guild_only()
async def slash_mesai_baslat(interaction: discord.Interaction):

    if not await kanal_kontrol(interaction):
        return

    if not await mesai_yonetici_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    sistem = mesai_verisi["sistem"]

    if sistem.get("aktif"):
        await gizli_yanit(
            interaction,
            f"Mesai sistemi zaten açık: <#{sistem.get('kanal_id')}>"
        )
        return

    await gizli_yanit(interaction, "Mesai paneli gönderildi.")

    mesaj = await interaction.channel.send(view=MesaiPanelView())

    sistem["aktif"] = True
    sistem["kanal_id"] = interaction.channel_id
    sistem["panel_id"] = mesaj.id
    mesai_kaydet()


@bot.tree.command(
    name="mesai-sistem-bitir",
    description="Mesai sistemini kapatır ve mesaideki herkesin mesaisini bitirir"
)
@app_commands.guild_only()
async def slash_mesai_bitir(interaction: discord.Interaction):

    if not await kanal_kontrol(interaction):
        return

    if not await mesai_yonetici_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    sistem = mesai_verisi["sistem"]

    if not sistem.get("aktif"):
        await gizli_yanit(interaction, "Mesai sistemi zaten kapalı.")
        return

    await interaction.response.defer(ephemeral=True)

    simdi = time.time()
    kanal_id = sistem.get("kanal_id")
    panel_id = sistem.get("panel_id")

    kapatilanlar = []
    silinecekler = []

    for uid in list(mesai_verisi["kullanicilar"].keys()):
        sonuc = mesai_bitir_durum(uid, simdi)

        if sonuc:
            sure, hb = sonuc
            kapatilanlar.append((uid, sure))

            if hb and hb.get("mesaj_id"):
                silinecekler.append(hb["mesaj_id"])

    sistem["aktif"] = False
    sistem["panel_id"] = None
    mesai_kaydet()

    await mesaj_sil(kanal_id, panel_id)

    for mesaj_id in silinecekler:
        await mesaj_sil(kanal_id, mesaj_id)

    for uid, sure in kapatilanlar:
        await mesai_log(
            f"<@{uid}> mesaisini bitirdi (mesai sistemi kapatıldı)\n"
            f"**Saat:** {zaman_yaz(simdi)}\n"
            f"**Süre:** {sure_yaz(sure)}",
            discord.Color.blurple()
        )

    await interaction.followup.send(
        view=v2_mesaj(
            f"Mesai sistemi kapatıldı. "
            f"**{len(kapatilanlar)}** kişinin mesaisi bitirildi."
        ),
        ephemeral=True
    )


@bot.tree.command(
    name="mesai-gor",
    description="Herkesin toplam mesai süresini gösterir"
)
@app_commands.guild_only()
async def slash_mesai_gor(interaction: discord.Interaction):

    if not await mesai_gor_yetkili_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    await interaction.response.defer()

    simdi = time.time()
    liste = []

    for uid, k in mesai_verisi["kullanicilar"].items():
        toplam = k.get("toplam", 0)
        mesaide = bool(k.get("baslangic"))

        if mesaide:
            toplam += simdi - k["baslangic"]

        if toplam <= 0 and not mesaide:
            continue

        liste.append((toplam, uid, mesaide))

    liste.sort(reverse=True)

    sistem = mesai_verisi["sistem"]

    if sistem.get("aktif"):
        durum = f"Sistem: **açık** (<#{sistem.get('kanal_id')}>)"
    else:
        durum = "Sistem: **kapalı**"

    if not liste:
        govde = "Henüz kayıtlı mesai yok."
    else:
        satirlar = []
        uzunluk = 0

        for sira, (toplam, uid, mesaide) in enumerate(liste, start=1):
            satir = f"{sira}. <@{uid}>\n**Mesai süresi:** {sure_yaz(toplam)}"

            if mesaide:
                satir += "  (şu an mesaide)"

            if uzunluk + len(satir) + 40 > 3300:
                satirlar.append("...")
                break

            satirlar.append(satir)
            uzunluk += len(satir) + 42

        govde = "\n\n".join(satirlar)
        govde = await kullanici_adlarini_ekle(govde)

    view = discord.ui.LayoutView()
    view.add_item(
        discord.ui.Container(
            discord.ui.TextDisplay("## Mesai Raporu"),
            discord.ui.TextDisplay(durum),
            discord.ui.Separator(),
            discord.ui.TextDisplay(govde),
            accent_colour=discord.Color.blurple()
        )
    )

    await interaction.followup.send(
        view=view,
        allowed_mentions=discord.AllowedMentions.none()
    )


etiket_veri = {"sayaclar": {"etiket": {}, "caps": {}}, "kayitlar": []}
ETIKET_REGEX = re.compile(r"<@[!&]?\d+>")


def etiket_yukle():
    try:
        with open(ETIKET_DOSYA, "r", encoding="utf-8") as dosya:
            veri = json.load(dosya)

        sayaclar = veri.get("sayaclar", {})

        if sayaclar and all(isinstance(v, int) for v in sayaclar.values()):
            sayaclar = {"etiket": sayaclar}

        etiket_veri["sayaclar"] = {
            "etiket": sayaclar.get("etiket", {}),
            "caps": sayaclar.get("caps", {}),
        }
        etiket_veri["kayitlar"] = veri.get("kayitlar", [])
    except (OSError, json.JSONDecodeError, AttributeError):
        pass


def etiket_kaydet():
    try:
        with open(ETIKET_DOSYA, "w", encoding="utf-8") as dosya:
            json.dump(etiket_veri, dosya, ensure_ascii=False, indent=4)
    except OSError:
        pass


etiket_yukle()


def etiket_kayit_ekle(
    uid, konu, tur, kanal_id, hedefler=(), basarili=True, icerik=None
):
    kayit = {
        "uid": str(uid),
        "zaman": time.time(),
        "konu": konu,
        "tur": tur,
        "kanal_id": kanal_id,
        "hedefler": [str(h) for h in hedefler],
        "basarili": basarili
    }

    if icerik:
        kayit["icerik"] = icerik[:100]

    etiket_veri["kayitlar"].append(kayit)

    if len(etiket_veri["kayitlar"]) > 2000:
        del etiket_veri["kayitlar"][:-2000]

    etiket_kaydet()


async def uyari_ilet(message, metin, cevap=True, dm=True):
    izin = discord.AllowedMentions(users=[message.author], replied_user=True)
    sohbet_metni = f"{message.author.mention} {metin}"

    try:
        if cevap:
            await message.reply(
                sohbet_metni,
                delete_after=10,
                allowed_mentions=izin
            )
        else:
            await message.channel.send(
                sohbet_metni,
                delete_after=10,
                allowed_mentions=izin
            )
    except discord.HTTPException:
        pass

    if dm:
        try:
            await message.author.send(f"**{message.guild.name}**\n{metin}")
        except discord.HTTPException:
            pass


def en_yuksek_rol_sirasi(uye):
    return max(
        (rol.position for rol in getattr(uye, "roles", [])),
        default=0
    )


def etiket_korunan_mi(uye, sunucu):
    roller = getattr(uye, "roles", [])

    if any(rol.id in ETIKET_KORUNAN_ROLLER for rol in roller):
        return True

    if ETIKET_UST_ROLLER_DAHIL:
        siralar = [
            sunucu.get_role(rol_id).position
            for rol_id in ETIKET_KORUNAN_ROLLER
            if sunucu.get_role(rol_id) is not None
        ]

        if siralar and en_yuksek_rol_sirasi(uye) >= min(siralar):
            return True

    return False


@bot.listen("on_message")
async def etiket_dinle(message):

    if not ayar_acik("etiket") or not ETIKET_KORUNAN_ROLLER:
        return

    if message.author.bot or message.guild is None:
        return

    if message.guild.id != GUILD_ID:
        return

    if getattr(message.channel, "category_id", None) != SISTEM_KATEGORI_ID:
        return

    if message.channel.id in CHANNEL_ROLES:
        return

    if message.attachments:
        return

    icerik = message.content

    if ETIKET_REGEX.sub("", icerik).strip():
        return

    etiketlenenler = [
        m for m in message.mentions
        if (f"<@{m.id}>" in icerik or f"<@!{m.id}>" in icerik)
        and m.id != message.author.id
        and not m.bot
    ]

    if not etiketlenenler:
        return

    if await sahip_mi(message.author):
        return

    if any(
        rol.id in ETIKET_MUAF_ROLLER
        for rol in getattr(message.author, "roles", [])
    ):
        return

    if wl_var(message.author, "etiket"):
        return

    hedefler = []

    for m in etiketlenenler:
        uye = m if hasattr(m, "roles") else message.guild.get_member(m.id)

        if uye is None or not etiket_korunan_mi(uye, message.guild):
            continue

        if ETIKET_UST_MUAF and (
            en_yuksek_rol_sirasi(message.author)
            >= en_yuksek_rol_sirasi(uye)
        ):
            continue

        hedefler.append(uye.id)

    if not hedefler:
        return

    etiket_kayit_ekle(
        str(message.author.id), "etiket", "uyari",
        message.channel.id, hedefler
    )

    await uyari_ilet(message, ETIKET_UYARI_METNI)


CAPS_TEMIZLE = re.compile(r"<a?:\w+:\d+>|<[@#][!&]?\d+>|https?://\S+")


def caps_mi(metin):
    metin = CAPS_TEMIZLE.sub("", metin)

    harfler = [h for h in metin if h.isalpha()]
    buyukler = sum(1 for h in harfler if h.isupper())

    if buyukler < CAPS_EN_AZ_BUYUK_HARF:
        return False

    return buyukler / len(harfler) >= CAPS_ORAN



@bot.listen("on_message")
async def caps_dinle(message):

    if not ayar_acik("caps"):
        return

    if message.author.bot or message.guild is None:
        return

    if message.guild.id != GUILD_ID:
        return

    if getattr(message.channel, "category_id", None) != SISTEM_KATEGORI_ID:
        return

    if not message.content or not caps_mi(message.content):
        return

    if await sahip_mi(message.author):
        return

    if any(
        rol.id in CAPS_MUAF_ROLLER
        for rol in getattr(message.author, "roles", [])
    ):
        return

    if wl_var(message.author, "caps"):
        return

    try:
        await message.delete()
    except discord.HTTPException:
        pass

    etiket_kayit_ekle(
        str(message.author.id), "caps", "uyari", message.channel.id,
        icerik=message.content
    )

    await uyari_ilet(message, CAPS_UYARI_METNI, cevap=False)


TR_SAAT = datetime.timezone(datetime.timedelta(hours=3))


async def etiket_liste_yetkili_mi(uye):
    if await bot.is_owner(uye):
        return True

    return any(
        rol.id in ETIKET_LISTE_ROLLERI
        for rol in getattr(uye, "roles", [])
    )


def tarih_coz(metin):
    if not metin or not metin.strip():
        return datetime.datetime.now(TR_SAAT).date()

    parcalar = re.split(r"[./\-\s]+", metin.strip())

    if len(parcalar) != 3 or not all(p.isdigit() for p in parcalar):
        return None

    gun, ay, yil = (int(p) for p in parcalar)

    if yil < 100:
        yil += 2000

    try:
        return datetime.date(yil, ay, gun)
    except ValueError:
        return None


@bot.tree.command(
    name="uyari-liste",
    description="Etiket ve caps uyarılarını, zaman aşımlarını listeler"
)
@app_commands.describe(
    konu="Hangi uyarılar listelensin",
    tarih="Gün.Ay.Yıl şeklinde (örn. 05.12.2026). Boş bırakırsan bugün",
    kisi="Sadece bu kişiyi göster. Boş bırakırsan herkes"
)
@app_commands.choices(konu=[
    app_commands.Choice(name="Etiket", value="etiket"),
    app_commands.Choice(name="Caps", value="caps"),
])
@app_commands.guild_only()
async def slash_uyari_liste(
    interaction: discord.Interaction,
    konu: app_commands.Choice[str],
    tarih: str = None,
    kisi: discord.Member = None
):

    if not await etiket_liste_yetkili_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    gun = tarih_coz(tarih)

    if gun is None:
        await gizli_yanit(
            interaction,
            "Tarihi gün.ay.yıl şeklinde yaz. Örnek: **05.12.2026**"
        )
        return

    await interaction.response.defer()

    kayitlar = [
        k for k in etiket_veri["kayitlar"]
        if k.get("konu", "etiket") == konu.value
        and datetime.datetime.fromtimestamp(k["zaman"], TR_SAAT).date() == gun
        and (kisi is None or k["uid"] == str(kisi.id))
    ]

    uyari_sayisi = sum(1 for k in kayitlar if k["tur"] == "uyari")
    ceza_sayisi = len(kayitlar) - uyari_sayisi

    if not kayitlar:
        govde = "Bu tarihte kayıtlı uyarı yok."
    else:
        satirlar = []
        uzunluk = 0

        for sira, k in enumerate(kayitlar, start=1):

            if k["tur"] == "uyari":
                tur = "Uyarı"
            elif k.get("basarili", True):
                tur = "Zaman aşımı"
            else:
                tur = "Zaman aşımı (uygulanamadı)"

            hedefler = k.get("hedefler", [])

            if konu.value == "etiket":
                detay = "Etiketlenen: " + ", ".join(f"<@{h}>" for h in hedefler)
            else:
                mesaj = k.get("icerik", "").replace("`", "'").replace("\n", " ")
                detay = f"Mesaj: {mesaj}"

            satir = (
                f"{sira}. <@{k['uid']}>\n"
                f"**{tur}** • {zaman_yaz(k['zaman'])} • <#{k['kanal_id']}>\n"
                f"{detay}"
            )

            pay = 40 * (1 + len(hedefler))

            if uzunluk + len(satir) + pay > 3200:
                satirlar.append("...")
                break

            satirlar.append(satir)
            uzunluk += len(satir) + pay + 2

        govde = "\n\n".join(satirlar)
        govde = await kullanici_adlarini_ekle(govde)

    parcalar = [
        discord.ui.TextDisplay(
            f"## Uyarı Listesi: {konu.name} • {gun.strftime('%d.%m.%Y')}"
        ),
        discord.ui.TextDisplay(
            f"**{uyari_sayisi}** uyarı"
            + (f", **{ceza_sayisi}** zaman aşımı" if ceza_sayisi else "")
        ),
    ]

    if kisi is not None:
        parcalar.append(
            discord.ui.TextDisplay(
                await kullanici_adlarini_ekle(f"Kişi: <@{kisi.id}>")
            )
        )

    parcalar.append(discord.ui.Separator())
    parcalar.append(discord.ui.TextDisplay(govde))

    view = discord.ui.LayoutView()
    view.add_item(
        discord.ui.Container(*parcalar, accent_colour=discord.Color.orange())
    )

    await interaction.followup.send(
        view=view,
        allowed_mentions=discord.AllowedMentions.none()
    )


@bot.tree.command(
    name="sil",
    description="Bu kanaldaki son mesajları siler"
)
@app_commands.describe(miktar="Silinecek mesaj sayısı (1-100)")
@app_commands.guild_only()
async def slash_sil(
    interaction: discord.Interaction,
    miktar: app_commands.Range[int, 1, 100] = 1
):

    if not await bot_yonetici_mi(interaction.user):
        await gizli_yanit(
            interaction,
            "Bu komutu kullanma yetkin yok."
        )
        return

    await interaction.response.defer(ephemeral=True)

    try:
        silinenler = await interaction.channel.purge(limit=miktar)

    except discord.Forbidden:
        await interaction.followup.send(
            view=v2_mesaj("Botun mesajları silme yetkisi yok."),
            ephemeral=True
        )
        return

    except discord.HTTPException:
        await interaction.followup.send(
            view=v2_mesaj("Mesajlar silinirken bir hata oluştu."),
            ephemeral=True
        )
        return

    await interaction.followup.send(
        view=v2_mesaj(f"**{len(silinenler)}** mesaj silindi."),
        ephemeral=True
    )


class WlKapsamSelect(discord.ui.Select):

    def __init__(self, tur, hid):
        self.tur = tur
        self.hid = str(hid)

        mevcut = set(wl_veri[tur].get(self.hid, []))

        secenekler = [
            discord.SelectOption(
                label="Hepsi",
                value="hepsi",
                default=len(mevcut) == len(KAPSAMLAR)
            )
        ]

        for kod, ad in KAPSAMLAR.items():
            secenekler.append(
                discord.SelectOption(
                    label=ad,
                    value=kod,
                    default=kod in mevcut
                )
            )

        super().__init__(
            placeholder="Kapsam seç",
            min_values=0,
            max_values=len(secenekler),
            options=secenekler
        )

    async def callback(self, interaction: discord.Interaction):

        if not await wl_yetkili_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok.")
            return

        onceki = set(wl_veri[self.tur].get(self.hid, []))
        secilen = set(self.values)
        onceki_hepsi = len(onceki) == len(KAPSAMLAR)

        if "hepsi" in secilen:
            if onceki_hepsi:
                yeni = secilen - {"hepsi"}
            else:
                yeni = set(KAPSAMLAR)
        elif onceki_hepsi:
            yeni = set()
        else:
            yeni = secilen

        if not await sahip_mi(interaction.user):
            yeni = (yeni - KISITLI_KAPSAMLAR) | (onceki & KISITLI_KAPSAMLAR)

        wl_veri[self.tur][self.hid] = [k for k in KAPSAMLAR if k in yeni]
        wl_kaydet()

        await interaction.response.edit_message(
            view=WlDuzenleView(self.tur, self.hid)
        )


class WlSilButton(discord.ui.Button):

    def __init__(self, tur, hid):
        self.tur = tur
        self.hid = str(hid)

        super().__init__(
            label="Whitelist'ten Çıkar",
            style=discord.ButtonStyle.danger
        )

    async def callback(self, interaction: discord.Interaction):

        if not await wl_yetkili_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok.")
            return

        mevcut = set(wl_veri[self.tur].get(self.hid, []))

        if mevcut & KISITLI_KAPSAMLAR and not await sahip_mi(interaction.user):
            await gizli_yanit(
                interaction,
                "Bu kaydı sadece bot sahibi çıkarabilir."
            )
            return

        wl_veri[self.tur].pop(self.hid, None)
        wl_kaydet()

        await interaction.response.edit_message(
            view=v2_mesaj("Whitelist'ten çıkarıldı.", discord.Color.green())
        )


class WlDuzenleView(discord.ui.LayoutView):

    def __init__(self, tur, hid):
        super().__init__(timeout=300)

        hid = str(hid)
        mevcut = wl_veri[tur].get(hid, [])

        if tur == "uyeler":
            baslik = "Üye"
            hedef = f"<@{hid}>"
        else:
            baslik = "Rol"
            hedef = f"<@&{hid}>"

        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay("## Whitelist Düzenle"),
                discord.ui.TextDisplay(
                    f"**{baslik}:** {hedef}\n"
                    f"**Kapsam:** {kapsam_yaz(mevcut)}"
                ),
                discord.ui.Separator(),
                discord.ui.ActionRow(WlKapsamSelect(tur, hid)),
                discord.ui.ActionRow(WlSilButton(tur, hid)),
                accent_colour=discord.Color.blurple()
            )
        )


class WlUyeModal(discord.ui.Modal, title="Whitelist'e Üye Ekle"):

    uye_id = discord.ui.TextInput(
        label="Üye ID",
        placeholder="Örn: 1137983475555766312",
        min_length=15,
        max_length=22
    )

    async def on_submit(self, interaction: discord.Interaction):

        metin = self.uye_id.value.strip()

        if not metin.isdecimal():
            await gizli_yanit(interaction, "Geçerli bir üye ID'si gir.")
            return

        uid = int(metin)
        uye = None

        if interaction.guild:
            uye = interaction.guild.get_member(uid)

            if uye is None:
                try:
                    uye = await interaction.guild.fetch_member(uid)
                except discord.HTTPException:
                    uye = None

        if uye is None:
            await gizli_yanit(
                interaction,
                "Bu ID'ye sahip bir üye sunucuda bulunamadı."
            )
            return

        wl_veri["uyeler"].setdefault(str(uid), [])
        wl_kaydet()

        await interaction.response.send_message(
            view=WlDuzenleView("uyeler", uid),
            ephemeral=True
        )


class WlRolSelect(discord.ui.RoleSelect):

    def __init__(self):
        super().__init__(
            placeholder="Eklenecek rolü seç",
            min_values=1,
            max_values=1
        )

    async def callback(self, interaction: discord.Interaction):

        if not await wl_yetkili_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok.")
            return

        rol = self.values[0]

        if rol.is_default():
            await gizli_yanit(interaction, "@everyone rolü eklenemez.")
            return

        wl_veri["roller"].setdefault(str(rol.id), [])
        wl_kaydet()

        await interaction.response.edit_message(
            view=WlDuzenleView("roller", rol.id)
        )


class WlRolEkleView(discord.ui.LayoutView):

    def __init__(self):
        super().__init__(timeout=300)

        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay("## Whitelist'e Rol Ekle"),
                discord.ui.ActionRow(WlRolSelect()),
                accent_colour=discord.Color.blurple()
            )
        )


class WlSecimSelect(discord.ui.Select):

    def __init__(self, tur, secenekler):
        self.tur = tur

        super().__init__(
            placeholder="Düzenlenecek kaydı seç",
            min_values=1,
            max_values=1,
            options=secenekler
        )

    async def callback(self, interaction: discord.Interaction):

        if not await wl_yetkili_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok.")
            return

        await interaction.response.edit_message(
            view=WlDuzenleView(self.tur, self.values[0])
        )


class WlSecimView(discord.ui.LayoutView):

    def __init__(self, tur, secenekler, toplam):
        super().__init__(timeout=300)

        baslik = "Üye" if tur == "uyeler" else "Rol"
        ek = f"\nİlk 25 kayıt gösteriliyor. Toplam: {toplam}" if toplam > 25 else ""

        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay(f"## Whitelist {baslik} Düzenle{ek}"),
                discord.ui.ActionRow(WlSecimSelect(tur, secenekler)),
                accent_colour=discord.Color.blurple()
            )
        )


async def wl_secim_ac(interaction, tur):
    kayitlar = list(wl_veri[tur].keys())

    if not kayitlar:
        await gizli_yanit(interaction, "Whitelist'te kayıt yok.")
        return

    await interaction.response.defer(ephemeral=True)

    secenekler = []

    for hid in kayitlar[:25]:
        if tur == "uyeler":
            uye = interaction.guild.get_member(int(hid)) if interaction.guild else None

            if uye is not None:
                ad = uye.display_name
            else:
                ad = await kullanici_adi(hid) or "Bilinmeyen"
        else:
            rol = interaction.guild.get_role(int(hid)) if interaction.guild else None
            ad = rol.name if rol else "Silinmiş rol"

        secenekler.append(
            discord.SelectOption(
                label=ad[:100],
                value=hid,
                description=kapsam_yaz(wl_veri[tur][hid])[:100]
            )
        )

    await interaction.followup.send(
        view=WlSecimView(tur, secenekler, len(kayitlar)),
        ephemeral=True
    )


async def wl_liste_gonder(interaction):
    uyeler = [
        f"<@{h}> • {kapsam_yaz(k)}" for h, k in wl_veri["uyeler"].items()
    ]
    roller = [
        f"<@&{h}> • {kapsam_yaz(k)}" for h, k in wl_veri["roller"].items()
    ]

    view = discord.ui.LayoutView()
    view.add_item(
        discord.ui.Container(
            discord.ui.TextDisplay("## Whitelist Listesi"),
            discord.ui.Separator(),
            discord.ui.TextDisplay(
                "**Üyeler**\n"
                + (satirlari_kes(uyeler, 1800) if uyeler else "Kayıt yok")
            ),
            discord.ui.TextDisplay(
                "**Roller**\n"
                + (satirlari_kes(roller, 1500) if roller else "Kayıt yok")
            ),
            accent_colour=discord.Color.blurple()
        )
    )

    await interaction.response.send_message(
        view=view,
        ephemeral=True,
        allowed_mentions=discord.AllowedMentions.none()
    )


class WlButton(discord.ui.Button):

    def __init__(self, action, label, style):
        self.action = action

        super().__init__(
            label=label,
            style=style,
            custom_id=f"wl:{action}"
        )

    async def callback(self, interaction: discord.Interaction):

        if not await wl_yetkili_mi(interaction.user):
            await gizli_yanit(interaction, "Bu paneli kullanma yetkin yok.")
            return

        if self.action == "uye_ekle":
            await interaction.response.send_modal(WlUyeModal())
            return

        if self.action == "rol_ekle":
            await interaction.response.send_message(
                view=WlRolEkleView(),
                ephemeral=True
            )
            return

        if self.action == "uye_duzenle":
            await wl_secim_ac(interaction, "uyeler")
            return

        if self.action == "rol_duzenle":
            await wl_secim_ac(interaction, "roller")
            return

        await wl_liste_gonder(interaction)


class WlPanelView(discord.ui.LayoutView):

    def __init__(self):
        super().__init__(timeout=None)

        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay("## Whitelist Paneli"),
                discord.ui.TextDisplay(
                    "Üye veya rol ekleyip kapsamlarını düzenleyebilirsiniz."
                ),
                discord.ui.Separator(),
                discord.ui.ActionRow(
                    WlButton("uye_ekle", "Üye Ekle",
                             discord.ButtonStyle.success),
                    WlButton("uye_duzenle", "Üye Düzenle",
                             discord.ButtonStyle.primary),
                    WlButton("rol_ekle", "Rol Ekle",
                             discord.ButtonStyle.success),
                    WlButton("rol_duzenle", "Rol Düzenle",
                             discord.ButtonStyle.primary),
                    WlButton("liste", "Liste",
                             discord.ButtonStyle.secondary),
                ),
                accent_colour=discord.Color.blurple()
            )
        )


@bot.tree.command(
    name="whitelist-panel",
    description="Whitelist panelini bu kanala gönderir"
)
@app_commands.guild_only()
async def slash_whitelist_panel(interaction: discord.Interaction):

    if not await wl_yetkili_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    await interaction.response.send_message(view=WlPanelView())


class KpButton(discord.ui.Button):

    def __init__(self, sistem):
        self.sistem = sistem
        acik = ayar_acik(sistem)

        super().__init__(
            label=f"{SISTEMLER[sistem]}: {'Açık' if acik else 'Kapalı'}",
            style=discord.ButtonStyle.success if acik else discord.ButtonStyle.danger
        )

    async def callback(self, interaction: discord.Interaction):

        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok.")
            return

        ayar_degistir(self.sistem)

        await interaction.response.edit_message(view=KontrolView())


class KpWlButton(discord.ui.Button):

    def __init__(self):
        super().__init__(
            label="Whitelist Paneli",
            style=discord.ButtonStyle.primary
        )

    async def callback(self, interaction: discord.Interaction):

        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok.")
            return

        await interaction.response.send_message(
            view=WlPanelView(),
            ephemeral=True
        )


class KontrolView(discord.ui.LayoutView):

    def __init__(self):
        super().__init__(timeout=600)

        sistemler = list(SISTEMLER.keys())

        durum = "\n".join(
            f"{'🟢' if ayar_acik(s) else '🔴'} {SISTEMLER[s]}"
            for s in sistemler
        )

        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay("## Kontrol Paneli"),
                discord.ui.TextDisplay(durum),
                discord.ui.Separator(),
                discord.ui.ActionRow(*[KpButton(s) for s in sistemler[:5]]),
                discord.ui.ActionRow(
                    *[KpButton(s) for s in sistemler[5:]],
                    KpWlButton()
                ),
                discord.ui.ActionRow(
                    BotMesajToggleButton(),
                    OtoCevapPanelButton()
                ),
                accent_colour=discord.Color.blurple()
            )
        )


@bot.tree.command(
    name="kontrol-paneli",
    description="Bot sistemlerini açıp kapatır ve whitelist'i yönetir"
)
@app_commands.guild_only()
async def slash_kontrol_paneli(interaction: discord.Interaction):

    if not await bot_yonetici_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    await interaction.response.send_message(
        view=KontrolView(),
        ephemeral=True
    )


async def cekilis_yetkili_mi(uye):
    if await bot_yonetici_mi(uye):
        return True

    izinler = getattr(uye, "guild_permissions", None)

    return bool(izinler and izinler.manage_guild)


def cekilis_yeni_taslak(kanal_id):
    return {
        "baslik": "Çekiliş",
        "aciklama": "",
        "odul": "",
        "sure": "",
        "kazanan": 1,
        "kanal_id": kanal_id,
        "rol_id": None,
        "etiket": False,
        "min_sunucu_gun": 0,
        "min_hesap_gun": 0,
    }


def cekilis_sartlari(c):
    sartlar = []

    if c.get("rol_id"):
        sartlar.append(f"<@&{c['rol_id']}> rolüne sahip olmak")

    if c.get("etiket"):
        sartlar.append("Bu sunucunun etiketini profilinde kullanmak")

    if c.get("min_sunucu_gun"):
        sartlar.append(f"Sunucuda en az {c['min_sunucu_gun']} gündür bulunmak")

    if c.get("min_hesap_gun"):
        sartlar.append(f"Hesabı en az {c['min_hesap_gun']} günlük olmak")

    return sartlar


async def panel_doldu(interaction):
    await gizli_yanit(
        interaction,
        "Panelin süresi doldu. /çekiliş başlat ile yeniden aç."
    )


async def cekilis_sart_hatasi(c, interaction):
    uye = interaction.user
    rol_id = c.get("rol_id")

    if rol_id and not any(
        rol.id == rol_id for rol in getattr(uye, "roles", [])
    ):
        return f"Katılmak için <@&{rol_id}> rolüne sahip olmalısın."

    simdi = datetime.datetime.now(datetime.timezone.utc)

    gun = c.get("min_sunucu_gun", 0)

    if gun:
        katilma = getattr(uye, "joined_at", None)

        if katilma is None or (simdi - katilma).days < gun:
            return f"Katılmak için sunucuda en az **{gun}** gündür bulunmalısın."

    gun = c.get("min_hesap_gun", 0)

    if gun and (simdi - uye.created_at).days < gun:
        return f"Katılmak için hesabın en az **{gun}** günlük olmalı."

    if c.get("etiket"):
        kullanici = uye

        try:
            kullanici = await bot.fetch_user(uye.id)
        except discord.HTTPException:
            pass

        grup = getattr(kullanici, "primary_guild", None)

        if (
            grup is None
            or getattr(grup, "id", None) != GUILD_ID
            or getattr(grup, "identity_enabled", True) is False
        ):
            return (
                "Katılmak için bu sunucunun etiketini "
                "profilinde kullanmalısın."
            )

    return None


class CekilisKatilButton(discord.ui.Button):

    def __init__(self, gid, disabled=False):
        self.gid = str(gid)

        super().__init__(
            label="Katıl",
            emoji="🎉",
            style=discord.ButtonStyle.success,
            custom_id=f"cekilis:katil:{gid}",
            disabled=disabled
        )

    async def callback(self, interaction: discord.Interaction):

        c = cekilis_veri.get(self.gid)

        if not c or c["bitti"] or time.time() >= c["bitis"]:
            await gizli_yanit(interaction, "Bu çekiliş sona erdi.")
            return

        await interaction.response.defer()

        uid = str(interaction.user.id)

        if uid in c["katilimcilar"]:
            c["katilimcilar"].remove(uid)
            mesaj = "Çekilişten ayrıldın."
        else:
            hata = await cekilis_sart_hatasi(c, interaction)

            if hata:
                await interaction.followup.send(
                    view=v2_mesaj(hata),
                    ephemeral=True
                )
                return

            c["katilimcilar"].append(uid)
            mesaj = "Çekilişe katıldın. Bol şans!"

        cekilis_kaydet()

        await interaction.edit_original_response(view=CekilisView(self.gid))

        await interaction.followup.send(view=v2_mesaj(mesaj), ephemeral=True)


class CekilisView(discord.ui.LayoutView):

    def __init__(self, gid):
        super().__init__(timeout=None)

        gid = str(gid)
        c = cekilis_veri[gid]
        bitti = c["bitti"]
        katilimci = len(c["katilimcilar"])
        baslik = c.get("baslik") or "Çekiliş"
        aciklama = c.get("aciklama") or ""
        sartlar = cekilis_sartlari(c)

        if bitti:
            kazananlar = c.get("kazananlar", [])

            if kazananlar:
                kazanan_yazi = ", ".join(f"<@{k}>" for k in kazananlar)
            else:
                kazanan_yazi = "Kazanan seçilemedi"

            ust = f"## 🎉 {baslik} (Bitti)"
            govde = (
                f"**Ödül:** {c['odul']}\n"
                f"**Kazanan:** {kazanan_yazi}\n"
                f"**Katılımcı:** {katilimci}\n"
                f"**Düzenleyen:** <@{c['sahip_id']}>"
            )
            renk = discord.Color.dark_grey()
        else:
            bitis = int(c["bitis"])

            ust = f"## 🎉 {baslik}"
            govde = (
                f"**Ödül:** {c['odul']}\n"
                f"**Bitiş:** <t:{bitis}:R> (<t:{bitis}:f>)\n"
                f"**Kazanan sayısı:** {c['kazanan']}\n"
                f"**Katılımcı:** {katilimci}\n"
                f"**Düzenleyen:** <@{c['sahip_id']}>"
            )
            renk = discord.Color.gold()

        parcalar = [discord.ui.TextDisplay(ust)]

        if aciklama:
            parcalar.append(discord.ui.TextDisplay(aciklama))

        parcalar.append(discord.ui.TextDisplay(govde))

        if sartlar and not bitti:
            parcalar.append(
                discord.ui.TextDisplay(
                    "**Şartlar**\n" + "\n".join(f"• {s}" for s in sartlar)
                )
            )

        parcalar.append(discord.ui.Separator())
        parcalar.append(
            discord.ui.ActionRow(CekilisKatilButton(gid, disabled=bitti))
        )

        self.add_item(discord.ui.Container(*parcalar, accent_colour=renk))


async def cekilis_sonuclandir(gid, yeniden=False):
    c = cekilis_veri.get(gid)

    if not c:
        return False

    if c["bitti"] and not yeniden:
        return False

    adaylar = list(c["katilimcilar"])
    kazananlar = random.sample(adaylar, min(c["kazanan"], len(adaylar)))

    c["bitti"] = True
    c["kazananlar"] = kazananlar
    cekilis_kaydet()

    kanal = await kanal_getir(c["kanal_id"])

    if kanal is None or not c.get("mesaj_id"):
        return True

    try:
        await kanal.get_partial_message(int(c["mesaj_id"])).edit(
            view=CekilisView(gid)
        )
    except (discord.HTTPException, AttributeError):
        pass

    if kazananlar:
        etiketler = ", ".join(f"<@{k}>" for k in kazananlar)
        metin = f"🎉 Tebrikler {etiketler}! **{c['odul']}** kazandınız."
    else:
        metin = (
            f"**{c['odul']}** çekilişine katılan olmadığı için "
            f"kazanan seçilemedi."
        )

    try:
        await kanal.send(
            metin,
            reference=discord.MessageReference(
                message_id=int(c["mesaj_id"]),
                channel_id=kanal.id,
                fail_if_not_exists=False
            ),
            allowed_mentions=discord.AllowedMentions(
                everyone=False,
                roles=False,
                users=[discord.Object(id=int(k)) for k in kazananlar]
            )
        )
    except discord.HTTPException:
        pass

    return True


@tasks.loop(seconds=10)
async def cekilis_dongusu():
    try:
        simdi = time.time()

        for gid, c in list(cekilis_veri.items()):
            if not c["bitti"] and simdi >= c["bitis"]:
                await cekilis_sonuclandir(gid)
    except Exception as hata:
        print(f"Çekiliş döngüsü hatası: {hata}")


cekilis_taslaklar = {}


class CekilisIcerikModal(discord.ui.Modal, title="Çekiliş İçeriği"):

    baslik = discord.ui.TextInput(
        label="Başlık",
        max_length=100
    )

    aciklama = discord.ui.TextInput(
        label="Açıklama",
        style=discord.TextStyle.paragraph,
        required=False,
        max_length=1000
    )

    odul = discord.ui.TextInput(
        label="Ödül",
        max_length=200
    )

    sure = discord.ui.TextInput(
        label="Süre (30dk, 2sa, 1g, 1sa30dk)",
        max_length=20
    )

    kazanan = discord.ui.TextInput(
        label="Kazanan sayısı (1-20)",
        max_length=2
    )

    def __init__(self, uid):
        super().__init__()
        self.uid = uid

        t = cekilis_taslaklar.get(uid, {})

        self.baslik.default = t.get("baslik") or None
        self.aciklama.default = t.get("aciklama") or None
        self.odul.default = t.get("odul") or None
        self.sure.default = t.get("sure") or None
        self.kazanan.default = str(t.get("kazanan", 1))

    async def on_submit(self, interaction: discord.Interaction):

        t = cekilis_taslaklar.get(self.uid)

        if t is None:
            await panel_doldu(interaction)
            return

        odul = self.odul.value.strip()
        sure = self.sure.value.strip()
        sayi = self.kazanan.value.strip()
        saniye = sure_coz(sure)

        if not odul:
            await gizli_yanit(interaction, "Ödül boş olamaz.")
            return

        if saniye is None or saniye < 10 or saniye > 30 * 86400:
            await gizli_yanit(
                interaction,
                "Süreyi şöyle yaz: **30dk**, **2sa**, **1g**, **1sa30dk**\n"
                "En az 10 saniye, en fazla 30 gün."
            )
            return

        if not sayi.isdecimal() or not 1 <= int(sayi) <= 20:
            await gizli_yanit(
                interaction,
                "Kazanan sayısı 1 ile 20 arasında olmalı."
            )
            return

        t["baslik"] = self.baslik.value.strip() or "Çekiliş"
        t["aciklama"] = self.aciklama.value.strip()
        t["odul"] = odul
        t["sure"] = sure
        t["kazanan"] = int(sayi)

        await interaction.response.edit_message(
            view=CekilisPanelView(self.uid)
        )


class CekilisSartModal(discord.ui.Modal, title="Ek Şartlar"):

    sunucu_gun = discord.ui.TextInput(
        label="Sunucuda en az kaç gün (0 = yok)",
        placeholder="0",
        required=False,
        max_length=4
    )

    hesap_gun = discord.ui.TextInput(
        label="Hesap yaşı en az kaç gün (0 = yok)",
        placeholder="0",
        required=False,
        max_length=5
    )

    def __init__(self, uid):
        super().__init__()
        self.uid = uid

        t = cekilis_taslaklar.get(uid, {})

        self.sunucu_gun.default = str(t.get("min_sunucu_gun", 0))
        self.hesap_gun.default = str(t.get("min_hesap_gun", 0))

    async def on_submit(self, interaction: discord.Interaction):

        t = cekilis_taslaklar.get(self.uid)

        if t is None:
            await panel_doldu(interaction)
            return

        sunucu = self.sunucu_gun.value.strip() or "0"
        hesap = self.hesap_gun.value.strip() or "0"

        if not sunucu.isdecimal() or not hesap.isdecimal():
            await gizli_yanit(interaction, "Gün sayıları sadece rakam olmalı.")
            return

        t["min_sunucu_gun"] = int(sunucu)
        t["min_hesap_gun"] = int(hesap)

        await interaction.response.edit_message(
            view=CekilisPanelView(self.uid)
        )


class CekilisKanalSelect(discord.ui.ChannelSelect):

    def __init__(self, uid):
        self.uid = uid

        super().__init__(
            channel_types=[discord.ChannelType.text, discord.ChannelType.news],
            placeholder="Çekiliş kanalı seç",
            min_values=1,
            max_values=1
        )

    async def callback(self, interaction: discord.Interaction):

        t = cekilis_taslaklar.get(self.uid)

        if t is None:
            await panel_doldu(interaction)
            return

        t["kanal_id"] = self.values[0].id

        await interaction.response.edit_message(
            view=CekilisPanelView(self.uid)
        )


class CekilisRolSelect(discord.ui.RoleSelect):

    def __init__(self, uid):
        self.uid = uid

        super().__init__(
            placeholder="Gerekli rol (isteğe bağlı)",
            min_values=0,
            max_values=1
        )

    async def callback(self, interaction: discord.Interaction):

        t = cekilis_taslaklar.get(self.uid)

        if t is None:
            await panel_doldu(interaction)
            return

        rol = self.values[0] if self.values else None

        if rol is not None and rol.is_default():
            rol = None

        t["rol_id"] = rol.id if rol else None

        await interaction.response.edit_message(
            view=CekilisPanelView(self.uid)
        )


async def cekilis_panelden_baslat(interaction, uid):
    t = cekilis_taslaklar.get(uid)

    if t is None:
        await panel_doldu(interaction)
        return

    saniye = sure_coz(t["sure"]) if t["sure"] else None

    if not t["odul"] or saniye is None:
        await gizli_yanit(
            interaction,
            "Önce İçeriği Düzenle butonundan başlık, ödül ve süreyi gir."
        )
        return

    kanal = await kanal_getir(t["kanal_id"])

    if kanal is None or not hasattr(kanal, "send"):
        await gizli_yanit(interaction, "Seçilen kanal bulunamadı.")
        return

    await interaction.response.defer()

    gid = str(int(time.time() * 1000))

    cekilis_veri[gid] = {
        "kanal_id": kanal.id,
        "mesaj_id": None,
        "baslik": t["baslik"],
        "aciklama": t["aciklama"],
        "odul": t["odul"],
        "kazanan": t["kazanan"],
        "bitis": time.time() + saniye,
        "sahip_id": interaction.user.id,
        "rol_id": t["rol_id"],
        "etiket": t["etiket"],
        "min_sunucu_gun": t["min_sunucu_gun"],
        "min_hesap_gun": t["min_hesap_gun"],
        "katilimcilar": [],
        "kazananlar": [],
        "bitti": False
    }

    try:
        mesaj = await kanal.send(
            view=CekilisView(gid),
            allowed_mentions=discord.AllowedMentions.none()
        )
    except discord.HTTPException:
        cekilis_veri.pop(gid, None)

        await interaction.followup.send(
            view=v2_mesaj(
                "Çekiliş mesajı gönderilemedi. "
                "Botun o kanalda mesaj atma yetkisi var mı?"
            ),
            ephemeral=True
        )
        return

    cekilis_veri[gid]["mesaj_id"] = mesaj.id
    cekilis_kaydet()
    cekilis_taslaklar.pop(uid, None)

    await interaction.edit_original_response(
        view=v2_mesaj(
            f"Çekiliş başlatıldı: {mesaj.jump_url}",
            discord.Color.green()
        )
    )


class CekilisPanelButton(discord.ui.Button):

    def __init__(self, uid, action, label, style):
        self.uid = uid
        self.action = action

        super().__init__(label=label, style=style)

    async def callback(self, interaction: discord.Interaction):

        t = cekilis_taslaklar.get(self.uid)

        if t is None:
            await panel_doldu(interaction)
            return

        if self.action == "icerik":
            await interaction.response.send_modal(CekilisIcerikModal(self.uid))
            return

        if self.action == "sartlar":
            await interaction.response.send_modal(CekilisSartModal(self.uid))
            return

        if self.action == "etiket":
            if not hasattr(discord.User, "primary_guild"):
                await gizli_yanit(
                    interaction,
                    "Kurulu discord.py sürümü sunucu etiketini desteklemiyor. "
                    "pip install -U discord.py ile güncelle."
                )
                return

            t["etiket"] = not t["etiket"]

            await interaction.response.edit_message(
                view=CekilisPanelView(self.uid)
            )
            return

        if self.action == "baslat":
            await cekilis_panelden_baslat(interaction, self.uid)
            return

        cekilis_taslaklar.pop(self.uid, None)

        await interaction.response.edit_message(
            view=v2_mesaj("Çekiliş oluşturma iptal edildi.")
        )


class CekilisPanelView(discord.ui.LayoutView):

    def __init__(self, uid):
        super().__init__(timeout=900)

        t = cekilis_taslaklar[uid]
        sartlar = cekilis_sartlari(t)
        aciklama = t["aciklama"][:300] or "Yok"

        ozet = (
            f"**Başlık:** {t['baslik']}\n"
            f"**Açıklama:** {aciklama}\n"
            f"**Ödül:** {t['odul'] or 'Ayarlanmadı'}\n"
            f"**Süre:** {t['sure'] or 'Ayarlanmadı'}\n"
            f"**Kazanan sayısı:** {t['kazanan']}\n"
            f"**Kanal:** <#{t['kanal_id']}>\n"
            f"**Şartlar:** "
            + ("\n" + "\n".join(f"• {s}" for s in sartlar) if sartlar else "Yok")
        )

        etiket_yazi = "Açık" if t["etiket"] else "Kapalı"

        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay("## Çekiliş Paneli"),
                discord.ui.TextDisplay(ozet),
                discord.ui.Separator(),
                discord.ui.ActionRow(CekilisKanalSelect(uid)),
                discord.ui.ActionRow(CekilisRolSelect(uid)),
                discord.ui.ActionRow(
                    CekilisPanelButton(
                        uid, "icerik", "İçeriği Düzenle",
                        discord.ButtonStyle.primary
                    ),
                    CekilisPanelButton(
                        uid, "sartlar", "Ek Şartlar",
                        discord.ButtonStyle.primary
                    ),
                    CekilisPanelButton(
                        uid, "etiket", f"Sunucu Etiketi: {etiket_yazi}",
                        discord.ButtonStyle.success if t["etiket"]
                        else discord.ButtonStyle.secondary
                    ),
                    CekilisPanelButton(
                        uid, "baslat", "Başlat",
                        discord.ButtonStyle.success
                    ),
                    CekilisPanelButton(
                        uid, "iptal", "İptal",
                        discord.ButtonStyle.danger
                    ),
                ),
                accent_colour=discord.Color.gold()
            )
        )


cekilis_grup = app_commands.Group(
    name="çekiliş",
    description="Çekiliş komutları",
    guild_only=True
)

bot.tree.add_command(cekilis_grup)


@cekilis_grup.command(name="başlat", description="Çekiliş oluşturma panelini açar")
async def cekilis_baslat(interaction: discord.Interaction):

    if not ayar_acik("cekilis"):
        await gizli_yanit(interaction, "Çekiliş sistemi şu an kapalı.")
        return

    if not await cekilis_yetkili_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    uid = interaction.user.id

    cekilis_taslaklar[uid] = cekilis_yeni_taslak(interaction.channel_id)

    await interaction.response.send_message(
        view=CekilisPanelView(uid),
        ephemeral=True
    )


async def cekilis_aktif_otomatik(interaction: discord.Interaction, current: str):
    secenekler = []

    for gid, c in cekilis_veri.items():
        if c["bitti"]:
            continue

        ad = c["odul"][:90]

        if current.lower() in ad.lower():
            secenekler.append(app_commands.Choice(name=ad, value=gid))

    return secenekler[:25]


async def cekilis_biten_otomatik(interaction: discord.Interaction, current: str):
    secenekler = []

    for gid, c in cekilis_veri.items():
        if not c["bitti"]:
            continue

        ad = c["odul"][:90]

        if current.lower() in ad.lower():
            secenekler.append(app_commands.Choice(name=ad, value=gid))

    return secenekler[-25:]


@cekilis_grup.command(
    name="bitir",
    description="Devam eden bir çekilişi hemen bitirir"
)
@app_commands.describe(cekilis="Bitirilecek çekiliş")
async def cekilis_bitir(interaction: discord.Interaction, cekilis: str):

    if not await cekilis_yetkili_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    c = cekilis_veri.get(cekilis)

    if not c or c["bitti"]:
        await gizli_yanit(interaction, "Devam eden böyle bir çekiliş bulunamadı.")
        return

    await interaction.response.defer(ephemeral=True)

    await cekilis_sonuclandir(cekilis)

    await interaction.followup.send(
        view=v2_mesaj("Çekiliş bitirildi."),
        ephemeral=True
    )


cekilis_bitir.autocomplete("cekilis")(cekilis_aktif_otomatik)


@cekilis_grup.command(
    name="yeniden-çek",
    description="Bitmiş bir çekiliş için yeniden kazanan seçer"
)
@app_commands.describe(cekilis="Yeniden çekilecek çekiliş")
async def cekilis_yeniden(interaction: discord.Interaction, cekilis: str):

    if not await cekilis_yetkili_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    c = cekilis_veri.get(cekilis)

    if not c or not c["bitti"]:
        await gizli_yanit(interaction, "Bitmiş böyle bir çekiliş bulunamadı.")
        return

    await interaction.response.defer(ephemeral=True)

    await cekilis_sonuclandir(cekilis, yeniden=True)

    await interaction.followup.send(
        view=v2_mesaj("Yeniden kazanan seçildi."),
        ephemeral=True
    )


cekilis_yeniden.autocomplete("cekilis")(cekilis_biten_otomatik)


@bot.tree.error
async def slash_hata(interaction: discord.Interaction, hata):
    print(f"Slash komut hatası: {hata}")

    try:
        if interaction.response.is_done():
            await interaction.followup.send(
                "Komut çalışırken bir hata oluştu.",
                ephemeral=True
            )
        else:
            await interaction.response.send_message(
                "Komut çalışırken bir hata oluştu.",
                ephemeral=True
            )
    except discord.HTTPException:
        pass



# ---------------- Yeni sistemler ----------------
BOT_MESAJ_KANAL_ID = 1439064569803833406
KARA_LISTE_KANAL_ID = 1332908551948996618
KARA_LISTE_YETKILI_ROL_ID = 1261812259852910622
MOD_TAG_YETKILI_ROL_ID = 1261812259852910622
MOD_TAG_BASMA_ROL_ID = 1091082089794916352
BOT_SAHIBI_ID = OWNER_ID
KARA_LISTE_WEBHOOK_ADI = "OİO | Kara Liste"
KARA_LISTE_AVATAR_URL = ""  # Kara liste görselinin doğrudan URL'sini buraya ekleyin.

KARA_LISTE_DOSYA = "kara_liste.json"
OTO_CEVAP_DOSYA = "oto_cevap.json"
kara_veri = json_yukle(KARA_LISTE_DOSYA, {
    "kisiler": [
        {"isim":"berkxnt","kodlar":["1","2","3","6"]},
        {"isim":"Sereflioglan","kodlar":["2"]},
        {"isim":"Ayazkaan253","kodlar":["7"]},
        {"isim":"DiffWingsHistory","kodlar":["5"]},
        {"isim":"Rip_Mete190","kodlar":["5"]},
        {"isim":"harun5443","kodlar":["5"]},
        {"isim":"Veldar_2101x","kodlar":["9"]},
        {"isim":"Dalgaalex","kodlar":["9"]},
        {"isim":"xemrx","kodlar":["9"]},
        {"isim":"Avusturya","kodlar":["6"]},
        {"isim":"dominas_efe","kodlar":["4"]},
        {"isim":"Nicatcofla","kodlar":["9"]},
        {"isim":"Mert07qwp","kodlar":["4"]},
        {"isim":"melihcan2727","kodlar":["3"]},
        {"isim":"Enverpasaninfedaisi","kodlar":["3"]},
        {"isim":"Athena_flooxy","kodlar":["3","9"]},
        {"isim":"edo41414141","kodlar":["3","7"]},
        {"isim":"kokosnuss_446","kodlar":["4"]},
        {"isim":"Doruk535309","kodlar":["5","1"]},
        {"isim":"Pacauncun9","kodlar":["3"]},
        {"isim":"yuso73773","kodlar":["5","4"]},
        {"isim":"XXXQQ3412","kodlar":["4"]},
        {"isim":"Bugruee","kodlar":["2","9"]},
        {"isim":"NoReaMe1","kodlar":["2","4","9"]},
        {"isim":"GeceninMarazi","kodlar":["6"]},
        {"isim":"mauro_icardi99058","kodlar":["5","9"]},
        {"isim":"Uldre3222","kodlar":["2","9"]},
        {"isim":"ahmetturman2023","kodlar":["1","5"]},
        {"isim":"majtars2","kodlar":["9"]},
        {"isim":"Hasan2000j","kodlar":["2","9"]},
        {"isim":"22_286727","kodlar":["9"]},
        {"isim":"Ömereis76","kodlar":["9"]},
        {"isim":"Garenkrath","kodlar":["2"]},
        {"isim":"Baymute9","kodlar":["9"]},
        {"isim":"laryhav","kodlar":["9"]},
        {"isim":"Nikolo15457","kodlar":["4"]},
        {"isim":"gaziogen","kodlar":["9"]},
        {"isim":"yusuffffoo","kodlar":["3"]},
        {"isim":"candalto346yedek","kodlar":["3","2"]},
        {"isim":"yusuffffoo","kodlar":["1","3","5","ddk"]},
        {"isim":"hearless5","kodlar":["ddk","mdk"]},
        {"isim":"Phoenix0123R","kodlar":["3"]}
    ],
    "gruplar":["NT Family","AYET","URAL","THA","Ravella Family","DAO  Osmanlı Ordusu","UÖA","Revenge Family","taiz Family","Duranlar Family","Merzheyzs Family"],
    "kamplar":["DA Devleti-î Âliyye"],
    "kodlar": {
        "1": "Oyun içi kurallara uymamak, reklam yapmak veya oyuncuları taciz etmek.",
        "2": "Ailevi değerlere, kamp yetkililerine veya OİO'ya hakaret/saygısızlık.",
        "3": "Admin veya Grup Abuse.",
        "4": "Dolandırıcılık girişimi veya sahte kanıt.",
        "5": "Oyun içinde düzeni bozmak veya isyan çıkarmak.",
        "6": "Kara listedeki gruplarda bulunmak.",
        "7": "Hile kullanmak veya rahatsız edici troll davranışları.",
        "8": "Gerçek para/dış kaynaklarla oyun içi eşya veya rol alım satımı.",
        "9": "Diğer sebepler."
    }
})
oto_veri = json_yukle(OTO_CEVAP_DOSYA, {"aktif": False, "kurallar": []})
if not isinstance(kara_veri, dict):
    kara_veri = {"kisiler": [], "gruplar": [], "kamplar": [], "kodlar": {}}
for _k in ("kisiler", "gruplar", "kamplar"):
    kara_veri.setdefault(_k, [])
kara_veri.setdefault("kodlar", {})

def kara_kaydet():
    json_kaydet(KARA_LISTE_DOSYA, kara_veri)

def oto_kaydet():
    json_kaydet(OTO_CEVAP_DOSYA, oto_veri)

def kara_sablon():
    kisi_satirlari = "\n".join(
        f"{k['isim']} " + ",".join(f"[{c}]" for c in k["kodlar"])
        for k in kara_veri["kisiler"]
    ) or "Henüz kişi yok"
    grup_satirlari = "\n".join(f"> {x}" for x in kara_veri["gruplar"]) or "> Henüz grup yok"
    kamp_satirlari = "\n".join(f"> {x}" for x in kara_veri["kamplar"]) or "> Henüz kamp yok"
    kod_satirlari = "\n".join(f"({k}) {v}" for k, v in kara_veri["kodlar"].items())
    return (
        "```md\n| OİO | Osmanlı Ordusu\n\n"
        "Kara Liste Kişiler:\n\n"
        + kisi_satirlari
        + "\n\n"
        "Kara Liste Kamplar:\n\n"
        + kamp_satirlari
        + "\n\n"
        "İttifak ordusunun karalistesinde olan kamplar...\n\n"
        "Kara Liste Gruplar:\n\n"
        + grup_satirlari
        + "\n\n"
        "Kara Liste Kodları:\n\n"
        + kod_satirlari
        + "\n\n"
        "Örnek;\n"
        "abc [1],[2],[3],[4],[5],[6],[7],[8],[9]\n\n"
        "> Not: Özel mesajlar üzerinde yaşanan olaylar (Kavga, Küfür vb.) kara listeye dahildir.\n\n"
        "+ Kara Listeye Alınanlar, Lütfen Dikkat:\n\n"
        "+ Kara listeye alınan oyuncular, belirli bir süre boyunca OİO topluluğuna erişim sağlayamazlar. "
        "Ancak bu süre zarfında hatalarından ders alarak ve kurallara saygı göstererek tekrar topluluğa katılabilirler. "
        "Her zaman dürüstlük, saygı ve hoşgörüye önem veriyoruz.\n\n"
        "Karalisteye kişi veya grup alırken gerekçe ve kanıtlarınızla dm üzerinden bir başkomutan'a yazınız. "
        "Yazıyı sil kopyala düzenle yapıştır yapmak yasaktır.\n\n"
        "Kara listeye herhangi birisini alırken onun Roblox ismiyle almalısınız Discord id veya Discord isim yasaktır. "
        "Bir kişiyi kara listeye alırken Roblox isminin yanına kodlarıda yazmayı unutmayın.\n"
        "```"
    )

async def kara_liste_guncelle(guild, kanal):
    # Önceki kara liste webhook'larını kaldırıp mesajı webhook üzerinden bırakır.
    for wh in await kanal.webhooks():
        if wh.name == KARA_LISTE_WEBHOOK_ADI:
            try: await wh.delete(reason="Kara liste mesajı yenileniyor")
            except discord.HTTPException: pass
    wh = await kanal.create_webhook(name=KARA_LISTE_WEBHOOK_ADI)
    try:
        content = kara_sablon().replace("```md\n", "").replace("\n```", "")
        avatar_bytes = None
        if KARA_LISTE_AVATAR_URL:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.get(KARA_LISTE_AVATAR_URL, timeout=15) as response:
                        if response.status == 200:
                            avatar_bytes = await response.read()
            except Exception:
                avatar_bytes = None
        # Discord content limit is 2000 chars; split only at line boundaries.
        chunks = []
        current = ""
        for line in content.splitlines(keepends=True):
            if len(current) + len(line) > 1750 and current:
                chunks.append(current); current = ""
            current += line
        if current: chunks.append(current)
        for chunk in chunks:
            kwargs = {"content": "```md\n" + chunk + "\n```",
                      "allowed_mentions": discord.AllowedMentions.none()}
            if avatar_bytes:
                kwargs["avatar"] = avatar_bytes
            await wh.send(**kwargs)
    finally:
        try: await wh.delete(reason="Mesaj gönderildi; webhook kaldırılıyor")
        except discord.HTTPException: pass

def kara_yetkili(interaction):
    return any(r.id == KARA_LISTE_YETKILI_ROL_ID for r in getattr(interaction.user, "roles", []))

def mod_tag_yetkili(interaction):
    return any(r.id == MOD_TAG_YETKILI_ROL_ID for r in getattr(interaction.user, "roles", []))

def mod_tag_basabilir(member):
    return any(r.id == MOD_TAG_BASMA_ROL_ID for r in getattr(member, "roles", []))

class BotMesajToggleButton(discord.ui.Button):
    def __init__(self):
        acik = ayar_acik("bot_mesaj_sil")
        super().__init__(label=f"Bot mesajı 12 sn sil: {'Açık' if acik else 'Kapalı'}",
                         style=discord.ButtonStyle.success if acik else discord.ButtonStyle.danger)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        ayar_degistir("bot_mesaj_sil")
        await interaction.response.edit_message(view=KontrolView())

@bot.listen("on_message")
async def bot_mesaj_temizle(message):
    if not ayar_acik("bot_mesaj_sil") or message.channel.id != BOT_MESAJ_KANAL_ID:
        return
    if message.author.bot:
        async def sil():
            await asyncio.sleep(12)
            try: await message.delete()
            except discord.HTTPException: pass
        asyncio.create_task(sil())

class OtoCevapPanelButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Oto Cevap Paneli", style=discord.ButtonStyle.primary)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        await interaction.response.send_message(view=OtoCevapView(), ephemeral=True)

class OtoCevapToggle(discord.ui.Button):
    def __init__(self):
        super().__init__(label=f"Oto cevap: {'Açık' if oto_veri.get('aktif') else 'Kapalı'}",
                         style=discord.ButtonStyle.success if oto_veri.get("aktif") else discord.ButtonStyle.danger)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        oto_veri["aktif"] = not oto_veri.get("aktif", False); oto_kaydet()
        await interaction.response.edit_message(view=OtoCevapView())

class OtoCevapEkleButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Tetikleyici / Cevap ekle", style=discord.ButtonStyle.primary)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        await interaction.response.send_modal(OtoCevapModal())

class OtoCevapModal(discord.ui.Modal, title="Oto cevap kuralı"):
    tetik = discord.ui.TextInput(label="Tetikleyici", max_length=100)
    cevap = discord.ui.TextInput(label="Cevap", style=discord.TextStyle.paragraph, max_length=1500)
    roller = discord.ui.TextInput(label="Rol ID'leri (virgülle, boş=herkes)", required=False)
    kapsam = discord.ui.TextInput(label="Kanal/kategori ID'leri (virgülle, boş=tümü)", required=False)
    async def on_submit(self, interaction):
        oto_veri.setdefault("kurallar", []).append({
            "tetik": str(self.tetik.value).strip().casefold(),
            "cevap": str(self.cevap.value),
            "roller": [int(x.strip()) for x in str(self.roller.value).split(",") if x.strip().isdigit()],
            "kapsam": [int(x.strip()) for x in str(self.kapsam.value).split(",") if x.strip().isdigit()]
        })
        oto_kaydet()
        await interaction.response.send_message("Oto cevap kuralı kaydedildi.", ephemeral=True)

class OtoCevapView(discord.ui.LayoutView):
    def __init__(self):
        super().__init__(timeout=300)
        rules = oto_veri.get("kurallar", [])
        self.add_item(discord.ui.Container(
            discord.ui.TextDisplay("## Oto Cevap Sistemi"),
            discord.ui.TextDisplay(f"Kurallar: {len(rules)} | Durum: {'Açık' if oto_veri.get('aktif') else 'Kapalı'}"),
            discord.ui.ActionRow(OtoCevapToggle(), OtoCevapEkleButton()),
            accent_colour=discord.Color.blurple()
        ))

@bot.listen("on_message")
async def oto_cevap_dinle(message):
    if message.author.bot or not message.guild or not oto_veri.get("aktif"):
        return
    text = message.content.casefold()
    for rule in oto_veri.get("kurallar", []):
        if rule.get("tetik") and rule["tetik"] in text:
            roles = rule.get("roller", [])
            if roles and not any(r.id in roles for r in getattr(message.author, "roles", [])):
                continue
            scopes = rule.get("kapsam", [])
            category_id = getattr(getattr(message.channel, "category", None), "id", None)
            if scopes and message.channel.id not in scopes and category_id not in scopes:
                continue
            try: await message.reply(rule["cevap"], mention_author=False)
            except discord.HTTPException: pass
            break

kara_group = app_commands.Group(name="kara", description="Kara liste komutları", guild_only=True)
bot.tree.add_command(kara_group)

def kara_kontrol(interaction):
    return interaction.channel_id == KARA_LISTE_KANAL_ID and kara_yetkili(interaction)

async def kara_yanit(interaction, msg):
    if interaction.response.is_done():
        await interaction.followup.send(msg, ephemeral=True)
    else:
        await interaction.response.send_message(msg, ephemeral=True)

@kara_group.command(name="liste-ekle", description="Kişiyi kara listeye ekler")
@app_commands.describe(kisi="Roblox kullanıcı adı", kod="Kodlar, örnek: 1 2 3")
async def kara_ekle(interaction: discord.Interaction, kisi: str, kod: str):
    if not kara_kontrol(interaction):
        await kara_yanit(interaction, "Bu komut yalnızca kara liste kanalında ve yetkili rolde kullanılabilir.")
        return
    codes = re.findall(r"[A-Za-z0-9]+", kod)
    if not codes or any(c not in kara_veri["kodlar"] and c not in {"ddk", "mdk"} for c in codes):
        await kara_yanit(interaction, "Kodlar 1-9 veya ddk/mdk olmalı.")
        return
    kara_veri["kisiler"] = [x for x in kara_veri["kisiler"] if x["isim"].casefold() != kisi.casefold()]
    kara_veri["kisiler"].append({"isim": kisi.strip(), "kodlar": list(dict.fromkeys(codes))})
    kara_kaydet()
    await kara_liste_guncelle(interaction.guild, interaction.guild.get_channel(KARA_LISTE_KANAL_ID))
    await kara_yanit(interaction, f"{kisi} kara listeye eklendi.")

@kara_group.command(name="liste-cikar", description="Kişiyi kara listeden çıkarır")
@app_commands.describe(kisi="Roblox kullanıcı adı")
async def kara_cikar(interaction: discord.Interaction, kisi: str):
    if not kara_kontrol(interaction):
        await kara_yanit(interaction, "Bu komut yalnızca kara liste kanalında ve yetkili rolde kullanılabilir.")
        return
    kara_veri["kisiler"] = [x for x in kara_veri["kisiler"] if x["isim"].casefold() != kisi.casefold()]
    kara_kaydet()
    await kara_liste_guncelle(interaction.guild, interaction.guild.get_channel(KARA_LISTE_KANAL_ID))
    await kara_yanit(interaction, f"{kisi} kara listeden çıkarıldı.")

async def kara_isim_komut(interaction, name, add, kind):
    if not kara_kontrol(interaction):
        await kara_yanit(interaction, "Bu komut yalnızca kara liste kanalında ve yetkili rolde kullanılabilir.")
        return
    field = "gruplar" if kind == "grup" else "kamplar"
    if add:
        if name not in kara_veri[field]:
            kara_veri[field].append(name)
    else:
        kara_veri[field] = [x for x in kara_veri[field] if x.casefold() != name.casefold()]
    kara_kaydet()
    await kara_liste_guncelle(interaction.guild, interaction.guild.get_channel(KARA_LISTE_KANAL_ID))
    await kara_yanit(interaction, f"{kind.title()} {'eklendi' if add else 'çıkarıldı'}: {name}")

@kara_group.command(name="grup-ekle", description="Kara listeye grup ekler")
@app_commands.describe(isim="Grup adı")
async def kara_grup_ekle(interaction: discord.Interaction, isim: str):
    await kara_isim_komut(interaction, isim, True, "grup")

@kara_group.command(name="grup-cikar", description="Kara listeden grup çıkarır")
@app_commands.describe(isim="Grup adı")
async def kara_grup_cikar(interaction: discord.Interaction, isim: str):
    await kara_isim_komut(interaction, isim, False, "grup")

@kara_group.command(name="kamp-ekle", description="Kara listeye kamp ekler")
@app_commands.describe(isim="Kamp adı")
async def kara_kamp_ekle(interaction: discord.Interaction, isim: str):
    await kara_isim_komut(interaction, isim, True, "kamp")

@kara_group.command(name="kamp-cikar", description="Kara listeden kamp çıkarır")
@app_commands.describe(isim="Kamp adı")
async def kara_kamp_cikar(interaction: discord.Interaction, isim: str):
    await kara_isim_komut(interaction, isim, False, "kamp")

class TagActiveButton(discord.ui.Button):
    def __init__(self, end_time):
        self.end_time = end_time
        super().__init__(label="✅", style=discord.ButtonStyle.success, custom_id=f"tagactive:{int(time.time())}")

    async def callback(self, interaction: discord.Interaction):
        if time.time() >= self.end_time:
            self.disabled = True
            try:
                await interaction.response.edit_message(view=self.view)
            except discord.HTTPException:
                pass
            return
        if not mod_tag_basabilir(interaction.user):
            await gizli_yanit(interaction, "Bu butona yalnızca belirtilen rol basabilir.")
            return
        self.view.participants.add(interaction.user.id)
        await interaction.response.send_message("Aktifliğin kaydedildi.", ephemeral=True)


class TagActiveView(discord.ui.View):
    def __init__(self, end_time, command_user_id):
        super().__init__(timeout=None)
        self.end_time = end_time
        self.command_user_id = command_user_id
        self.participants = set()
        self.button = TagActiveButton(end_time)
        self.add_item(self.button)


@bot.tree.command(name="mod-tag", description="Belirlenen kanalda süreli aktiflik testi başlatır")
@app_commands.describe(kanal="Aktiflik testinin gönderileceği kanal", sure="Süre (saniye)")
@app_commands.guild_only()
async def mod_tag(interaction: discord.Interaction, kanal: discord.TextChannel, sure: app_commands.Range[int, 5, 86400]):
    if not mod_tag_yetkili(interaction):
        await gizli_yanit(interaction, "Bu komut için yetkin yok.")
        return

    end = time.time() + int(sure)
    view = TagActiveView(end, interaction.user.id)

    await interaction.response.send_message("Aktiflik testi gönderildi.", ephemeral=True)

    content = f"<@&{MOD_TAG_BASMA_ROL_ID}> Bu bir aktiflik testidir aşağıdaki butona basarak aktif olduğunuzu belirtin."
    msg = await kanal.send(
        content=content,
        view=view,
        allowed_mentions=discord.AllowedMentions(roles=[discord.Object(id=MOD_TAG_BASMA_ROL_ID)])
    )

    await asyncio.sleep(int(sure))

    view.button.disabled = True
    try:
        await msg.edit(view=view)
    except discord.HTTPException:
        pass

    mentions = " ".join(f"<@{uid}>" for uid in sorted(view.participants)) or "Kimse butona basmadı."
    report = f"**Mod Tag sonucu** ({kanal.mention})\nSüre: {sure} saniye\nBasanlar:\n{mentions}"

    for uid in {interaction.user.id, BOT_SAHIBI_ID}:
        try:
            user = await bot.fetch_user(uid)
            await user.send(report)
        except (discord.HTTPException, discord.NotFound):
            pass


bot.run(TOKEN)
