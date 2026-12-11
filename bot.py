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


TOKEN = os.getenv("TOKEN") or os.getenv("DISCORD_TOKEN") or "YENI_TOKEN_BURAYA"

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
    1529858230694711296: 1261812259852910622,  # Sunucu Öneri
    1562863015634800640: 976540354671161404,   # Map Öneri
}

ONERI_KANAL_TIPI = {
    1529858230694711296: "sunucu_oneri",
    1562863015634800640: "map_oneri",
}

DATA_FILE = "suggestions.json"

# Bot mesajı silme sistemi (kontrol panelinden ayarlanır)
BOT_SIL_DOSYA = "bot_sil.json"
bot_sil_ayar = {
    "aktif": True,
    "saniye": 12,
    "kanallar": [1439064569803833406],
    "muaf_roller": [],
}

# Rol log sistemi
ROL_LOG_KANAL_ID = 1577742670325874840
ROL_LOG_ROLLER = {
    1567616803163869306,
    1567230840897798266,
    1557145786150813747,
    1567617296460030123,
    1460792420127211602,
    1567616807916015616,
    1078756785596399676,
    1429531702195388437,
    1578723693671088228,  # Oyun Like Favori
    1578723743176462397,  # Like Favori Yetkilisi
}

# Like Favori / SS onay sistemi
SS_KANAL_ID = 1578722952655151115
SS_YETKILI_ROL_ID = 1578723743176462397
SS_VERILECEK_ROL_ID = 1578723693671088228
SS_LOG_KANAL_ID = 1577742670325874840
SS_DOSYA = "ss_onay.json"
ss_veri = {}  # message_id -> data

KOMUT_DOSYA = "komutlar.json"
komut_ayar = {"kapali": []}  # kapali komut adlari (qualified_name)


# Yoklama
YOKLAMA_DOSYA = "yoklama.json"
yoklama_veri = {}  # message_id -> data



SISTEM_KATEGORI_ID = 1332899221556301877

WL_DOSYA = "whitelist.json"
AYAR_DOSYA = "ayarlar.json"
CEKILIS_DOSYA = "cekilis.json"

SISTEMLER = {
    "sunucu_oneri": "Sunucu Öneri",
    "map_oneri": "Map Öneri",
    "aktif": "Aktiflik",
    "mesai": "Mesai",
    "etiket": "Etiket",
    "caps": "Caps",
    "cekilis": "Çekiliş",
    "bot_cevap": "Bot Cevabı",
    "like_favori": "Like Favori SS",
}

KAPSAMLAR = {
    "caps": "Caps",
    "etiket": "Etiket",
    "bot_yonet": "Botu Yönetme",
    "wl_gorevlisi": "Whitelist Görevlisi",
    "mod_yoklama": "MOD Yoklama",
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
intents.members = True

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

# Eski "oneri" ayarını yeni anahtarlara taşı
if "oneri" in ayarlar and "sunucu_oneri" not in ayarlar:
    ayarlar["sunucu_oneri"] = ayarlar.get("oneri", True)
    ayarlar["map_oneri"] = ayarlar.get("oneri", True)

wl_veri = {"uyeler": {}, "roller": {}}
_wl_dosyasi = json_yukle(WL_DOSYA, {})
if isinstance(_wl_dosyasi, dict):
    wl_veri["uyeler"].update(_wl_dosyasi.get("uyeler", {}))
    wl_veri["roller"].update(_wl_dosyasi.get("roller", {}))

cekilis_veri = {}
_cekilis_dosyasi = json_yukle(CEKILIS_DOSYA, {})
if isinstance(_cekilis_dosyasi, dict):
    cekilis_veri.update(_cekilis_dosyasi)

# Bot silme ayarlarını yükle
_bot_sil = json_yukle(BOT_SIL_DOSYA, {})
if isinstance(_bot_sil, dict) and _bot_sil:
    bot_sil_ayar.update(_bot_sil)
    bot_sil_ayar.setdefault("kanallar", [1439064569803833406])
    bot_sil_ayar.setdefault("muaf_roller", [])
    bot_sil_ayar.setdefault("saniye", 12)
    bot_sil_ayar.setdefault("aktif", True)

def bot_sil_kaydet():
    json_kaydet(BOT_SIL_DOSYA, bot_sil_ayar)

# Yoklama verisini yükle
_yok = json_yukle(YOKLAMA_DOSYA, {})
if isinstance(_yok, dict):
    yoklama_veri.update(_yok)

def yoklama_kaydet():
    json_kaydet(YOKLAMA_DOSYA, yoklama_veri)

_ss = json_yukle(SS_DOSYA, {})
if isinstance(_ss, dict):
    ss_veri.update(_ss)

def ss_kaydet():
    json_kaydet(SS_DOSYA, ss_veri)

_kom = json_yukle(KOMUT_DOSYA, {})
if isinstance(_kom, dict):
    komut_ayar["kapali"] = list(_kom.get("kapali", []))

def komut_kaydet():
    json_kaydet(KOMUT_DOSYA, komut_ayar)

def komut_acik(ad: str) -> bool:
    return ad not in set(komut_ayar.get("kapali", []))

def komut_degistir(ad: str) -> bool:
    kapali = set(komut_ayar.get("kapali", []))
    if ad in kapali:
        kapali.discard(ad)
        komut_ayar["kapali"] = list(kapali)
        komut_kaydet()
        return True
    kapali.add(ad)
    komut_ayar["kapali"] = list(kapali)
    komut_kaydet()
    return False

def sure_ayristir(metin: str) -> int:
    """1sa 27dk 30sn / 1s 27d 30s / 90 / 1:27:30 gibi süreleri saniyeye çevirir."""
    if not metin:
        return 0
    metin = metin.strip().lower().replace(" ", "")
    if not metin:
        return 0
    # sadece sayı
    if metin.isdigit():
        return int(metin)
    # saat:dakika:saniye
    if ":" in metin:
        parcalar = metin.split(":")
        try:
            parcalar = [int(p) for p in parcalar]
        except ValueError:
            return 0
        if len(parcalar) == 3:
            return parcalar[0] * 3600 + parcalar[1] * 60 + parcalar[2]
        if len(parcalar) == 2:
            return parcalar[0] * 60 + parcalar[1]
        return 0
    toplam = 0
    for m in re.finditer(r"(\d+)\s*(sa|saat|s|h|dk|dakika|d|m|sn|saniye|sec)?", metin):
        sayi = int(m.group(1))
        birim = m.group(2) or "s"
        if birim in ("sa", "saat", "h"):
            toplam += sayi * 3600
        elif birim in ("dk", "dakika", "d", "m"):
            toplam += sayi * 60
        else:
            toplam += sayi
    return toplam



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


class OneriPersistentView(discord.ui.View):
    """Bot yeniden baslayinca butonlarin calismasi icin klasik View kaydi."""

    def __init__(self, oneri_id: str):
        super().__init__(timeout=None)
        oneri_id = str(oneri_id)
        oneri = oneri_verileri.get(oneri_id, {})
        disabled = oneri.get("status", "pending") != "pending"
        self.add_item(OneriButton(oneri_id, "up", "Mantıklı",
                                  discord.ButtonStyle.success, disabled))
        self.add_item(OneriButton(oneri_id, "down", "Mantıksız",
                                  discord.ButtonStyle.danger, disabled))
        self.add_item(OneriButton(oneri_id, "approve", "Onayla",
                                  discord.ButtonStyle.success, disabled))
        self.add_item(OneriButton(oneri_id, "reject", "Reddet",
                                  discord.ButtonStyle.danger, disabled))


class OneriView(discord.ui.LayoutView):

    def __init__(self, oneri_id):
        super().__init__(timeout=None)

        oneri_id = str(oneri_id)
        oneri = oneri_verileri.get(oneri_id)
        if not oneri:
            self.add_item(discord.ui.Container(
                discord.ui.TextDisplay("Bu öneri artık mevcut değil."),
                accent_colour=discord.Color.red()
            ))
            return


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
        pending = 0
        for oneri_id, oneri in list(oneri_verileri.items()):
            if oneri.get("status") != "pending":
                continue
            try:
                bot.add_view(OneriPersistentView(str(oneri_id)))
                pending += 1
            except Exception as e:
                print(f"Oneri view kayit hatasi {oneri_id}: {e}")
        print(f"Bekleyen oneri butonlari yuklendi: {pending}")

        bot.add_view(MesaiPanelView())
        bot.add_view(WlPanelView())

        for uid, k in mesai_verisi["kullanicilar"].items():
            if k.get("hatirlatici"):
                bot.add_view(HbView(uid))

        for gid, c in cekilis_veri.items():
            if not c.get("bitti"):
                bot.add_view(CekilisView(gid))

        for mid, yd in list(yoklama_veri.items()):
            if not yd.get("kapali"):
                try:
                    bot.add_view(YoklamaView(mid))
                except Exception:
                    pass

        for sid, sd in list(ss_veri.items()):
            if not sd.get("bitti"):
                try:
                    bot.add_view(SsOnayView(sid, int(sd.get("user_id", 0))))
                except Exception:
                    pass

        views_registered = True

    if not mesai_dongusu.is_running():
        mesai_dongusu.start()

    if not cekilis_dongusu.is_running():
        cekilis_dongusu.start()

    if not hatirlatici_dongusu.is_running():
        hatirlatici_dongusu.start()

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

    if message.channel.id not in CHANNEL_ROLES:
        return

    oneri_tipi = ONERI_KANAL_TIPI.get(message.channel.id, "sunucu_oneri")
    if not ayar_acik(oneri_tipi):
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
        "thread_id": None,
        "tip": oneri_tipi,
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
            bot.add_view(OneriPersistentView(oneri_id))
        except Exception as e:
            print(f"Oneri persistent kayit hatasi: {e}")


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

# Varsayilanlari sistem kaydina isle
mesai_verisi["sistem"].setdefault("komut_kanal_id", MESAI_KOMUT_KANAL_ID)
mesai_verisi["sistem"].setdefault("log_kanal_id", MESAI_LOG_KANAL_ID)


def mesai_komut_kanal_id():
    return int(mesai_verisi["sistem"].get("komut_kanal_id") or MESAI_KOMUT_KANAL_ID)


def mesai_log_kanal_id():
    return int(mesai_verisi["sistem"].get("log_kanal_id") or MESAI_LOG_KANAL_ID)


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
    kanal = await kanal_getir(mesai_log_kanal_id())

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
    if interaction.channel_id != mesai_komut_kanal_id():
        await gizli_yanit(
            interaction,
            f"Bu komut sadece <#{mesai_komut_kanal_id()}> kanalında kullanılabilir."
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
        await mesai_dm_gonder(
            uid,
            f"**Mesainiz bitirildi.**\n"
            f"Mesai sistemi yönetici tarafından kapatıldı.\n"
            f"**Süre:** {sure_yaz(sure)}\n"
            f"**Saat:** {zaman_yaz(simdi)}"
        )

    await interaction.followup.send(
        view=v2_mesaj(
            f"Mesai sistemi kapatıldı. "
            f"**{len(kapatilanlar)}** kişinin mesaisi bitirildi. "
            f"Kişilere DM gönderildi."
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

        onceki = ayar_acik(self.sistem)
        yeni = ayar_degistir(self.sistem)

        # Mesai kontrol panelinden kapatilirsa o an mesaide olanlari bitir + DM
        if self.sistem == "mesai" and onceki and not yeni:
            simdi = time.time()
            kapatilanlar = []
            for uid in list(mesai_verisi["kullanicilar"].keys()):
                sonuc = mesai_bitir_durum(uid, simdi)
                if sonuc:
                    sure, hb = sonuc
                    kapatilanlar.append((uid, sure))
                    if hb and hb.get("mesaj_id"):
                        await mesaj_sil(
                            mesai_verisi["sistem"].get("kanal_id"),
                            hb["mesaj_id"]
                        )
            for uid, sure in kapatilanlar:
                await mesai_log(
                    f"<@{uid}> mesaisini bitirdi (kontrol panelinden kapatildi)\n"
                    f"**Saat:** {zaman_yaz(simdi)}\n"
                    f"**Süre:** {sure_yaz(sure)}",
                    discord.Color.blurple()
                )
                await mesai_dm_gonder(
                    uid,
                    f"**Mesainiz bitirildi.**\n"
                    f"Mesai sistemi kontrol panelinden kapatildi.\n"
                    f"**Süre:** {sure_yaz(sure)}\n"
                    f"**Saat:** {zaman_yaz(simdi)}"
                )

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
        sn = int(bot_sil_ayar.get("saniye", 12))
        bot_sil_durum = (
            f"Bot mesaj sil: {'Açık' if bot_sil_ayar.get('aktif', True) else 'Kapalı'} | "
            f"{sn}s | {len(bot_sil_ayar.get('kanallar', []))} kanal | "
            f"{len(bot_sil_ayar.get('muaf_roller', []))} muaf rol"
        )
        ek_durum = (
            f"Komut mesaj silme: {'Açık' if komut_temizle.get('aktif') else 'Kapalı'} "
            f"({len(komut_temizle.get('kanallar', []))} kanal, {len(komut_temizle.get('muaf_roller', []))} muaf rol)\n"
            f"Sa-as: {'Açık' if sa_as_ayar.get('aktif') else 'Kapalı'} | "
            f"Hatırlatıcı: {'Açık' if hatirlatici.get('aktif') else 'Kapalı'}"
        )

        self.add_item(
            discord.ui.Container(
                discord.ui.TextDisplay("## Kontrol Paneli"),
                discord.ui.TextDisplay(durum),
                discord.ui.TextDisplay(bot_sil_durum),
                discord.ui.TextDisplay(ek_durum),
                discord.ui.Separator(),
                discord.ui.ActionRow(*[KpButton(s) for s in sistemler[:3]]),
                discord.ui.ActionRow(*[KpButton(s) for s in sistemler[3:6]]),
                discord.ui.ActionRow(*[KpButton(s) for s in sistemler[6:9]]),
                discord.ui.ActionRow(KpWlButton()),
                discord.ui.ActionRow(
                    BotMesajToggleButton(),
                    BotMesajAyarButton(),
                    OtoCevapPanelButton(),
                    KomutTemizleToggle(),
                    KomutTemizleAyarButton()
                ),
                discord.ui.ActionRow(
                    SaAsToggle(),
                    HatirlaticiToggle(),
                    HatirlaticiAyarButton(),
                    HatirlaticiKanalButton(),
                    MesaiDuzenleButton()
                ),
                discord.ui.ActionRow(HatirlaticiSimdiGonderButton()),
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
KARA_LISTE_AVATAR_URL = ""  # Opsiyonel HTTPS URL; bos ise kara_avatar.jpg kullanilir
KARA_LISTE_AVATAR_DOSYA = "kara_avatar.jpg"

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
# Eski kamp kayıtlarını yeni grup/kamp listesine taşı; hiçbir kayıt kaybolmasın.
kara_veri["gruplar"] = list(dict.fromkeys(
    list(kara_veri.get("gruplar", [])) + list(kara_veri.get("kamplar", []))
))
kara_veri["kamplar"] = []
kara_veri.setdefault("kodlar", {})

def kara_kaydet():
    json_kaydet(KARA_LISTE_DOSYA, kara_veri)

# Taşınan eski kamp kayıtlarını dosyaya yaz.
kara_kaydet()

def oto_kaydet():
    json_kaydet(OTO_CEVAP_DOSYA, oto_veri)

def kara_sablon():
    kisi_satirlari = "\n".join(
        f"{k['isim']} " + ",".join(f"[{c}]" for c in k["kodlar"])
        for k in kara_veri["kisiler"]
    ) or "Henüz kişi yok"
    grup_satirlari = "\n".join(f"> {x}" for x in kara_veri["gruplar"]) or "> Henüz grup yok"
    kod_satirlari = "\n".join(f"({k}) {v}" for k, v in kara_veri["kodlar"].items())
    return (
        "```md\n| OİO | Osmanlı Ordusu\n\n"
        "Kara Liste Kişiler:\n\n"
        + kisi_satirlari
        + "\n\n"
        "Kara Liste Gruplar/Kamplar:\n\n"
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

async def kara_avatar_bytes():
    try:
        if os.path.isfile(KARA_LISTE_AVATAR_DOSYA):
            with open(KARA_LISTE_AVATAR_DOSYA, "rb") as f:
                return f.read()
    except OSError:
        pass
    if KARA_LISTE_AVATAR_URL:
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(KARA_LISTE_AVATAR_URL, timeout=10) as response:
                    if response.status == 200:
                        return await response.read()
        except Exception:
            pass
    return None


async def kara_liste_guncelle(guild, kanal):
    """Kara listeyi WEBHOOK ile gonderir (dosya yok)."""
    if kanal is None:
        return

    avatar = await kara_avatar_bytes()
    wh = None
    try:
        for w in await kanal.webhooks():
            if w.name == KARA_LISTE_WEBHOOK_ADI:
                wh = w
                break
    except discord.HTTPException as e:
        print(f"kara webhook liste hata: {e}")

    if wh is None:
        try:
            kwargs = {"name": KARA_LISTE_WEBHOOK_ADI}
            if avatar:
                kwargs["avatar"] = avatar
            wh = await kanal.create_webhook(**kwargs)
        except discord.HTTPException as e:
            print(f"kara webhook olusturma hata: {e}")
            return

    if avatar:
        try:
            await wh.edit(avatar=avatar, name=KARA_LISTE_WEBHOOK_ADI)
        except discord.HTTPException:
            pass

    # Ham sablon (md code block ile)
    raw = kara_sablon().strip()
    if raw.startswith("```"):
        body = raw
    else:
        body = f"```md\n{raw}\n```"

    send_kw = {
        "username": KARA_LISTE_WEBHOOK_ADI,
        "allowed_mentions": discord.AllowedMentions.none(),
    }

    # 1) Tek content mesaji (2000 alti)
    if len(body) <= 2000:
        try:
            await wh.send(content=body, **send_kw)
            try:
                await wh.delete(reason="Kara liste mesajı gönderildi; geçici webhook temizlendi.")
            except discord.HTTPException as e:
                print(f"kara webhook silme hata: {e}")
            return
        except discord.HTTPException as e:
            print(f"kara webhook content hata: {e}")

    # 2) Embed ile (description max 4096) — hâlâ webhook, dosya degil
    # Sablonu parcala, tek seferde en fazla 10 embed
    plain = kara_sablon().replace("```md\n", "").replace("\n```", "").strip()
    chunks = []
    cur = ""
    for line in plain.splitlines(keepends=True):
        if len(cur) + len(line) > 3900 and cur:
            chunks.append(cur)
            cur = line
        else:
            cur += line
    if cur:
        chunks.append(cur)
    if not chunks:
        chunks = ["(bos)"]

    embeds = []
    for i, ch in enumerate(chunks[:10]):
        desc = f"```md\n{ch}```"
        if len(desc) > 4096:
            desc = desc[:4090] + "```"
        if i == 0:
            embeds.append(discord.Embed(
                title="OİO | Kara Liste",
                description=desc,
                color=discord.Color.dark_red(),
            ))
        else:
            embeds.append(discord.Embed(
                description=desc,
                color=discord.Color.dark_red(),
            ))

    try:
        await wh.send(embeds=embeds, **send_kw)
        try:
            await wh.delete(reason="Kara liste mesajı gönderildi; geçici webhook temizlendi.")
        except discord.HTTPException as e:
            print(f"kara webhook silme hata: {e}")
        return
    except discord.HTTPException as e:
        print(f"kara webhook embed hata: {e}")

    # 3) Son care: kisa content parcalari (yine webhook, dosya yok)
    plain = kara_sablon().strip()
    part = ""
    parts = []
    for line in plain.splitlines(keepends=True):
        if len(part) + len(line) > 1900 and part:
            parts.append(part)
            part = line
        else:
            part += line
    if part:
        parts.append(part)
    for i, p in enumerate(parts[:5]):
        try:
            await wh.send(
                content=f"```md\n{p}\n```"[:2000],
                **send_kw,
            )
        except discord.HTTPException as e:
            print(f"kara webhook parca {i} hata: {e}")
            break
    try:
        await wh.delete(reason="Kara liste mesajı gönderildi; geçici webhook temizlendi.")
    except discord.HTTPException as e:
        print(f"kara webhook silme hata: {e}")


def kara_yetkili(interaction):
    return any(r.id == KARA_LISTE_YETKILI_ROL_ID for r in getattr(interaction.user, "roles", []))

def mod_tag_yetkili(interaction):
    return any(r.id == MOD_TAG_YETKILI_ROL_ID for r in getattr(interaction.user, "roles", []))

def mod_tag_basabilir(member):
    return any(r.id == MOD_TAG_BASMA_ROL_ID for r in getattr(member, "roles", []))

class BotMesajToggleButton(discord.ui.Button):
    def __init__(self):
        acik = bool(bot_sil_ayar.get("aktif", True))
        sn = int(bot_sil_ayar.get("saniye", 12))
        super().__init__(
            label=f"Bot sil: {'Açık' if acik else 'Kapalı'} ({sn}sn)",
            style=discord.ButtonStyle.success if acik else discord.ButtonStyle.danger
        )
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        bot_sil_ayar["aktif"] = not bool(bot_sil_ayar.get("aktif", True))
        bot_sil_kaydet()
        await interaction.response.edit_message(view=KontrolView())



# ---------------- Komut mesajı temizleme (kullanıcı mesajları) ----------------
KOMUT_TEMIZLE_DOSYA = "komut_mesaj_sil.json"
komut_temizle = json_yukle(KOMUT_TEMIZLE_DOSYA, {
    "aktif": False, "kanallar": [], "muaf_roller": []
})
komut_temizle.setdefault("aktif", False)
komut_temizle.setdefault("kanallar", [])
komut_temizle.setdefault("muaf_roller", [])

def komut_temizle_kaydet():
    json_kaydet(KOMUT_TEMIZLE_DOSYA, komut_temizle)

class KomutTemizleToggle(discord.ui.Button):
    def __init__(self):
        acik = bool(komut_temizle.get("aktif"))
        super().__init__(label=f"Komut mesaj silme: {'Açık' if acik else 'Kapalı'}",
                         style=discord.ButtonStyle.success if acik else discord.ButtonStyle.danger)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        komut_temizle["aktif"] = not komut_temizle.get("aktif", False)
        komut_temizle_kaydet()
        await interaction.response.edit_message(view=KontrolView())

class KomutTemizleAyarButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Komut Silme Ayarları", style=discord.ButtonStyle.secondary)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        await interaction.response.send_message(
            "Çalışacağı kanalları ve muaf rolleri aşağıdan seç. Seçimler anında kaydedilir.",
            view=KomutTemizleSecimView(), ephemeral=True
        )

class KomutKanalSelect(discord.ui.ChannelSelect):
    def __init__(self):
        super().__init__(placeholder="Çalışacağı kanalları seç", min_values=0, max_values=25,
                         channel_types=[discord.ChannelType.text, discord.ChannelType.news])
    async def callback(self, interaction):
        komut_temizle["kanallar"] = [x.id for x in self.values]
        komut_temizle_kaydet()
        await interaction.response.send_message(f"{len(self.values)} kanal kaydedildi.", ephemeral=True)

class KomutMuafRolSelect(discord.ui.RoleSelect):
    def __init__(self):
        super().__init__(placeholder="Muaf rolleri seç", min_values=0, max_values=25)
    async def callback(self, interaction):
        komut_temizle["muaf_roller"] = [x.id for x in self.values]
        komut_temizle_kaydet()
        await interaction.response.send_message(f"{len(self.values)} muaf rol kaydedildi.", ephemeral=True)

class KomutTemizleSecimView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=300)
        self.add_item(KomutKanalSelect())
        self.add_item(KomutMuafRolSelect())

@bot.listen("on_message")
async def komut_mesajlarini_temizle(message):
    if message.author.bot or not komut_temizle.get("aktif"):
        return
    if message.guild is None or message.channel.id not in set(komut_temizle.get("kanallar", [])):
        return
    muaf = set(komut_temizle.get("muaf_roller", []))
    if muaf and any(r.id in muaf for r in getattr(message.author, "roles", [])):
        return
    try:
        await message.delete()
    except discord.HTTPException as e:
        print(f"Komut mesajı silinemedi: {e}")

# ---------------- Sa-as karşılama ----------------
SA_AS_KANAL_ID = 1439064569803833406
SA_AS_DOSYA = "sa_as.json"
sa_as_ayar = json_yukle(SA_AS_DOSYA, {"aktif": False})
sa_as_ayar.setdefault("aktif", False)

def sa_as_kaydet():
    json_kaydet(SA_AS_DOSYA, sa_as_ayar)

class SaAsToggle(discord.ui.Button):
    def __init__(self):
        acik = bool(sa_as_ayar.get("aktif"))
        super().__init__(label=f"Sa-as: {'Açık' if acik else 'Kapalı'}",
                         style=discord.ButtonStyle.success if acik else discord.ButtonStyle.danger)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        sa_as_ayar["aktif"] = not sa_as_ayar.get("aktif", False)
        sa_as_kaydet()
        await interaction.response.edit_message(view=KontrolView())

def sa_as_normalize(text):
    import unicodedata
    text = unicodedata.normalize("NFKD", text.casefold()).replace("ı", "i")
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]+", " ", text).strip()

@bot.listen("on_message")
async def sa_as_cevapla(message):
    if message.author.bot or not sa_as_ayar.get("aktif"):
        return
    if message.channel.id != SA_AS_KANAL_ID:
        return
    normalized = sa_as_normalize(message.content)
    if normalized in {"sa", "selamun aleykum", "selamin aleykum", "selamun aleykum"}:
        try:
            await message.channel.send("Aleyküm Selam, Hoşgeldin")
        except discord.HTTPException as e:
            print(f"Sa-as cevap hatası: {e}")

# ---------------- Hatırlatıcı ----------------
HATIRLATICI_DOSYA = "hatirlatici.json"
hatirlatici = json_yukle(HATIRLATICI_DOSYA, {
    "aktif": False, "mesaj": "Hatırlatma!", "aralik": 5400, "kanallar": [],
    "sonraki": 0, "gunler": [], "saat_araligi": ""
})
for _k, _v in {
    "aktif": False, "mesaj": "Hatırlatma!", "aralik": 5400, "kanallar": [],
    "sonraki": 0, "gunler": [], "saat_araligi": ""
}.items():
    hatirlatici.setdefault(_k, _v)


def hatirlatici_kaydet():
    json_kaydet(HATIRLATICI_DOSYA, hatirlatici)


_GUN_ALIASES = {
    "pazartesi": 0, "pzt": 0,
    "sali": 1, "salı": 1,
    "carsamba": 2, "çarşamba": 2, "cars": 2,
    "persembe": 3, "perşembe": 3,
    "cuma": 4,
    "cumartesi": 5, "cts": 5,
    "pazar": 6, "paz": 6,
}


def hatirlatici_gunleri_ayristir(metin):
    temiz = str(metin or "").strip().lower()
    if not temiz:
        return []
    parcalar = re.split(r"[\s,;]+", temiz)
    sonuc = []
    for parca in parcalar:
        gun = _GUN_ALIASES.get(parca)
        if gun is None:
            raise ValueError(f"Geçersiz gün: {parca}")
        if gun not in sonuc:
            sonuc.append(gun)
    return sonuc


def hatirlatici_saat_araligi_ayristir(metin):
    temiz = str(metin or "").strip()
    if not temiz:
        return ""
    parcalar = temiz.split()
    if len(parcalar) != 2:
        raise ValueError("Saat aralığını '12:00 19:00' şeklinde yaz.")
    try:
        bas = datetime.datetime.strptime(parcalar[0], "%H:%M").time()
        bit = datetime.datetime.strptime(parcalar[1], "%H:%M").time()
    except ValueError:
        raise ValueError("Saatleri 24 saat biçiminde, örneğin '12:00 19:00' yaz.")
    if bas == bit:
        raise ValueError("Başlangıç ve bitiş saati aynı olamaz.")
    return f"{bas.strftime('%H:%M')} {bit.strftime('%H:%M')}"


def hatirlatici_zamani_uygun_mu():
    simdi = datetime.datetime.now()
    gunler = hatirlatici.get("gunler") or []
    if gunler and simdi.weekday() not in gunler:
        return False
    aralik = str(hatirlatici.get("saat_araligi") or "").strip()
    if not aralik:
        return True
    bas_str, bit_str = aralik.split()
    bas = datetime.datetime.strptime(bas_str, "%H:%M").time()
    bit = datetime.datetime.strptime(bit_str, "%H:%M").time()
    su_an = simdi.time()
    if bas < bit:
        return bas <= su_an < bit
    # Gece yarısını aşan aralık, ör. 22:00 06:00
    return su_an >= bas or su_an < bit


async def hatirlatici_mesajlarini_gonder():
    gonderilen = 0
    for kanal_id in list(hatirlatici.get("kanallar", [])):
        kanal = bot.get_channel(int(kanal_id))
        if kanal is None:
            try:
                kanal = await bot.fetch_channel(int(kanal_id))
            except (discord.HTTPException, discord.NotFound, discord.Forbidden):
                continue
        try:
            await kanal.send(
                str(hatirlatici.get("mesaj", "Hatırlatma!")),
                allowed_mentions=discord.AllowedMentions.none()
            )
            gonderilen += 1
        except discord.HTTPException as e:
            print(f"Hatırlatıcı gönderilemedi ({kanal_id}): {e}")
    return gonderilen


class HatirlaticiToggle(discord.ui.Button):
    def __init__(self):
        acik = bool(hatirlatici.get("aktif"))
        super().__init__(label=f"Hatırlatıcı: {'Açık' if acik else 'Kapalı'}",
                         style=discord.ButtonStyle.success if acik else discord.ButtonStyle.danger)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        hatirlatici["aktif"] = not hatirlatici.get("aktif", False)
        if hatirlatici["aktif"]:
            # Açıldığı anda ilk gönderimi yap; sonraki gönderimler aralığa göre planlanır.
            hatirlatici["sonraki"] = time.time()
        hatirlatici_kaydet()
        await interaction.response.edit_message(view=KontrolView())


class HatirlaticiAyarButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Hatırlatıcı Ayarları", style=discord.ButtonStyle.secondary)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        await interaction.response.send_modal(HatirlaticiModal())


class HatirlaticiModal(discord.ui.Modal, title="Hatırlatıcı Ayarları"):
    mesaj = discord.ui.TextInput(label="Gönderilecek mesaj", style=discord.TextStyle.paragraph,
                                 max_length=1800, required=True)
    aralik = discord.ui.TextInput(label="Aralık (örn. 1 saat 30 dakika)", max_length=60, required=True)
    gunler = discord.ui.TextInput(label="Günler (boş = her gün)", placeholder="Pazartesi Salı Çarşamba",
                                  max_length=150, required=False)
    saatler = discord.ui.TextInput(label="Saat aralığı (boş = her saat)", placeholder="12:00 19:00",
                                   max_length=20, required=False)
    def __init__(self):
        super().__init__()
        self.mesaj.default = str(hatirlatici.get("mesaj", "Hatırlatma!"))[:1800]
        self.aralik.default = "1 saat 30 dakika"
        mevcut_gunler = hatirlatici.get("gunler") or []
        gun_adlari = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
        self.gunler.default = " ".join(gun_adlari[g] for g in mevcut_gunler)
        self.saatler.default = str(hatirlatici.get("saat_araligi", ""))
    async def on_submit(self, interaction):
        saniye = sure_ayristir(str(self.aralik.value))
        if saniye < 60 or saniye > 2592000:
            await interaction.response.send_message("Aralık en az 1 dakika, en fazla 30 gün olmalı.", ephemeral=True)
            return
        try:
            gunler = hatirlatici_gunleri_ayristir(self.gunler.value)
            saat_araligi = hatirlatici_saat_araligi_ayristir(self.saatler.value)
        except ValueError as e:
            await interaction.response.send_message(str(e), ephemeral=True)
            return
        hatirlatici["mesaj"] = str(self.mesaj.value)
        hatirlatici["aralik"] = saniye
        hatirlatici["gunler"] = gunler
        hatirlatici["saat_araligi"] = saat_araligi
        if hatirlatici.get("aktif") and not hatirlatici.get("sonraki"):
            hatirlatici["sonraki"] = time.time()
        hatirlatici_kaydet()
        await interaction.response.send_message(
            "Mesaj, aralık, günler ve saat aralığı kaydedildi. Boş günler her gün; boş saat aralığı tüm saatler demektir.",
            ephemeral=True
        )


class HatirlaticiKanalSelect(discord.ui.ChannelSelect):
    def __init__(self):
        super().__init__(placeholder="Hatırlatıcının gönderileceği kanalları seç",
                         min_values=0, max_values=25,
                         channel_types=[discord.ChannelType.text, discord.ChannelType.news])
    async def callback(self, interaction):
        hatirlatici["kanallar"] = [x.id for x in self.values]
        hatirlatici_kaydet()
        await interaction.response.send_message(f"{len(self.values)} kanal kaydedildi.", ephemeral=True)


class HatirlaticiKanalButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Hatırlatıcı Kanallarını Seç", style=discord.ButtonStyle.secondary)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        view = discord.ui.View(timeout=300)
        view.add_item(HatirlaticiKanalSelect())
        await interaction.response.send_message("Hatırlatıcının gönderileceği kanalları seç:", view=view, ephemeral=True)


class HatirlaticiSimdiGonderButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Şimdi Gönder", style=discord.ButtonStyle.primary)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        if not hatirlatici.get("kanallar"):
            await gizli_yanit(interaction, "Önce hatırlatıcı kanallarını seçmelisin."); return
        await interaction.response.defer(ephemeral=True)
        adet = await hatirlatici_mesajlarini_gonder()
        # Manuel gönderimden sonra da sayaç, tanımlı aralık kadar ileriden başlasın.
        hatirlatici["sonraki"] = time.time() + max(60, int(hatirlatici.get("aralik", 5400)))
        hatirlatici_kaydet()
        await interaction.followup.send(f"Hatırlatıcı {adet} kanala gönderildi.", ephemeral=True)


@tasks.loop(seconds=20)
async def hatirlatici_dongusu():
    if not hatirlatici.get("aktif") or time.time() < float(hatirlatici.get("sonraki", 0)):
        return
    if not hatirlatici.get("kanallar") or not hatirlatici_zamani_uygun_mu():
        return
    await hatirlatici_mesajlarini_gonder()
    # Aralık, gerçek gönderimden sonra sayılmaya başlar.
    hatirlatici["sonraki"] = time.time() + max(60, int(hatirlatici.get("aralik", 5400)))
    hatirlatici_kaydet()


@hatirlatici_dongusu.before_loop
async def hatirlatici_hazirlik():
    await bot.wait_until_ready()


class MesaiDuzenleButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Mesai Düzenle", style=discord.ButtonStyle.secondary)

    async def callback(self, interaction: discord.Interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok.")
            return
        await interaction.response.send_modal(MesaiDuzenleModal())


class MesaiDuzenleModal(discord.ui.Modal, title="Mesai Sistemi Ayarları"):
    komut_kanal = discord.ui.TextInput(
        label="Mesai komut / panel kanal ID",
        required=True,
        max_length=25,
    )
    log_kanal = discord.ui.TextInput(
        label="Mesai log / detay kanal ID",
        required=True,
        max_length=25,
    )

    def __init__(self):
        super().__init__()
        self.komut_kanal.default = str(mesai_komut_kanal_id())
        self.log_kanal.default = str(mesai_log_kanal_id())

    async def on_submit(self, interaction: discord.Interaction):
        try:
            k1 = int(str(self.komut_kanal.value).strip())
            k2 = int(str(self.log_kanal.value).strip())
        except ValueError:
            await interaction.response.send_message("Kanal ID sayi olmali.", ephemeral=True)
            return
        mesai_verisi["sistem"]["komut_kanal_id"] = k1
        mesai_verisi["sistem"]["log_kanal_id"] = k2
        mesai_kaydet()
        await interaction.response.send_message(
            f"Mesai kanallari kaydedildi.\\nKomut: <#{k1}>\\nLog: <#{k2}>",
            ephemeral=True
        )


class BotMesajAyarButton(discord.ui.Button):
    def __init__(self):
        super().__init__(label="Bot Sil Ayarları", style=discord.ButtonStyle.secondary)
    async def callback(self, interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Bu işlem için yetkin yok."); return
        await interaction.response.send_modal(BotSilAyarModal())

class BotSilAyarModal(discord.ui.Modal, title="Bot Mesaj Silme Ayarları"):
    saniye = discord.ui.TextInput(label="Silme süresi (saniye)", default=None, max_length=6, required=True)
    kanallar = discord.ui.TextInput(
        label="Kanal ID'leri (virgülle)",
        style=discord.TextStyle.paragraph,
        required=False,
        placeholder="1439064569803833406, ..."
    )
    muaf = discord.ui.TextInput(
        label="Muaf rol ID'leri (virgülle)",
        style=discord.TextStyle.paragraph,
        required=False,
        placeholder="Boş bırakılabilir"
    )
    def __init__(self):
        super().__init__()
        self.saniye.default = str(int(bot_sil_ayar.get("saniye", 12)))
        self.kanallar.default = ", ".join(str(x) for x in bot_sil_ayar.get("kanallar", []))
        self.muaf.default = ", ".join(str(x) for x in bot_sil_ayar.get("muaf_roller", []))
    async def on_submit(self, interaction: discord.Interaction):
        try:
            sn = max(1, min(3600, int(str(self.saniye.value).strip())))
        except ValueError:
            await interaction.response.send_message("Saniye sayı olmalı.", ephemeral=True)
            return
        kanallar = [int(x.strip()) for x in str(self.kanallar.value).split(",") if x.strip().isdigit()]
        muaf = [int(x.strip()) for x in str(self.muaf.value).split(",") if x.strip().isdigit()]
        bot_sil_ayar["saniye"] = sn
        bot_sil_ayar["kanallar"] = kanallar or list(bot_sil_ayar.get("kanallar", []))
        bot_sil_ayar["muaf_roller"] = muaf
        bot_sil_kaydet()
        await interaction.response.send_message(
            f"Bot sil ayarları kaydedildi. Süre: {sn}s | Kanallar: {len(bot_sil_ayar['kanallar'])} | Muaf rol: {len(muaf)}",
            ephemeral=True
        )

@bot.listen("on_message")
async def bot_mesaj_temizle(message):
    if not bot_sil_ayar.get("aktif", True):
        return
    if not message.author.bot:
        return
    # Kendi mesajlarini silme
    if bot.user and message.author.id == bot.user.id:
        return
    if message.channel.id not in set(bot_sil_ayar.get("kanallar", [])):
        return
    muaf = set(bot_sil_ayar.get("muaf_roller", []) or [])
    if muaf:
        # Webhook / integration mesajlarında author.roles olmayabilir
        roller = getattr(message.author, "roles", None)
        if roller and any(r.id in muaf for r in roller):
            return
    sn = int(bot_sil_ayar.get("saniye", 12))
    async def sil():
        await asyncio.sleep(max(1, sn))
        try:
            await message.delete()
        except discord.HTTPException:
            pass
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
    sil = discord.ui.TextInput(
        label="Cevabı kaç sn sonra sil (0=silme)",
        required=False,
        default="0",
        max_length=5
    )
    async def on_submit(self, interaction):
        try:
            sil_sn = max(0, int(str(self.sil.value or "0").strip() or "0"))
        except ValueError:
            sil_sn = 0
        oto_veri.setdefault("kurallar", []).append({
            "tetik": str(self.tetik.value).strip().casefold(),
            "cevap": str(self.cevap.value),
            "roller": [int(x.strip()) for x in str(self.roller.value).split(",") if x.strip().isdigit()],
            "kapsam": [int(x.strip()) for x in str(self.kapsam.value).split(",") if x.strip().isdigit()],
            "sil_saniye": sil_sn,
        })
        oto_kaydet()
        await interaction.response.send_message(
            f"Oto cevap kuralı kaydedildi. Silme: {sil_sn}s" if sil_sn else "Oto cevap kuralı kaydedildi.",
            ephemeral=True
        )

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
            try:
                sent = await message.reply(rule["cevap"], mention_author=False)
                sil_sn = int(rule.get("sil_saniye") or 0)
                if sil_sn > 0:
                    async def _sil(m=sent, sn=sil_sn):
                        await asyncio.sleep(sn)
                        try:
                            await m.delete()
                        except discord.HTTPException:
                            pass
                    asyncio.create_task(_sil())
            except discord.HTTPException:
                pass
            break

async def kara_islem_log(interaction, islem: str, detay: str):
    kanal = interaction.guild.get_channel(SS_LOG_KANAL_ID) if interaction.guild else None
    if kanal is None:
        try:
            kanal = await bot.fetch_channel(SS_LOG_KANAL_ID)
        except discord.HTTPException:
            return
    now = int(time.time())
    view = discord.ui.LayoutView()
    view.add_item(discord.ui.Container(
        discord.ui.TextDisplay("## Kara Liste Log"),
        discord.ui.TextDisplay(
            f"**Yetkili:** {interaction.user.mention} (@{interaction.user.name})\n"
            f"**İşlem:** {islem}\n"
            f"**Detay:** {detay}\n"
            f"**Kanal:** <#{interaction.channel_id}>\n"
            f"**Saat:** <t:{now}:F>"
        ),
        accent_colour=discord.Color.dark_red()
    ))
    try:
        await kanal.send(view=view, allowed_mentions=discord.AllowedMentions.none())
    except discord.HTTPException:
        pass

kara_group = app_commands.Group(name="kara", description="Kara liste komutları", guild_only=True)
bot.tree.add_command(kara_group)

def kara_kontrol(interaction):
    return interaction.channel_id == KARA_LISTE_KANAL_ID and kara_yetkili(interaction)


async def kara_yanit(interaction, msg):
    try:
        if interaction.response.is_done():
            await interaction.followup.send(msg, ephemeral=True)
        else:
            await interaction.response.send_message(msg, ephemeral=True)
    except discord.HTTPException as e:
        print(f"kara_yanit hata: {e}")


async def _kara_defer(interaction):
    try:
        if not interaction.response.is_done():
            await interaction.response.defer(ephemeral=True)
        return True
    except discord.HTTPException as e:
        print(f"kara defer hata: {e}")
        return False


@kara_group.command(name="liste-ekle", description="Kişiyi kara listeye ekler")
@app_commands.describe(kisi="Roblox kullanıcı adı", kod="Kodlar, örnek: 1 2 3")
async def kara_ekle(interaction: discord.Interaction, kisi: str, kod: str):
    try:
        if not kara_kontrol(interaction):
            await kara_yanit(interaction, "Bu komut yalnızca kara liste kanalında ve yetkili rolde kullanılabilir.")
            return
        if not await _kara_defer(interaction):
            return
        codes = re.findall(r"[A-Za-z0-9]+", kod)
        if not codes or any(c not in kara_veri["kodlar"] and c not in {"ddk", "mdk"} for c in codes):
            await interaction.followup.send("Kodlar 1-9 veya ddk/mdk olmalı.", ephemeral=True)
            return
        kara_veri["kisiler"] = [x for x in kara_veri["kisiler"] if x["isim"].casefold() != kisi.casefold()]
        kara_veri["kisiler"].append({"isim": kisi.strip(), "kodlar": list(dict.fromkeys(codes))})
        kara_kaydet()
        try:
            await kara_liste_guncelle(interaction.guild, interaction.guild.get_channel(KARA_LISTE_KANAL_ID))
        except Exception as e:
            print(f"kara_liste_guncelle: {e}")
            await interaction.followup.send(f"{kisi} kaydedildi ama kanal mesaji guncellenemedi: {e}", ephemeral=True)
            try:
                await kara_islem_log(interaction, "liste-ekle", f"{kisi} | kod: {kod}")
            except Exception:
                pass
            return
        await interaction.followup.send(f"{kisi} kara listeye eklendi.", ephemeral=True)
        try:
            await kara_islem_log(interaction, "liste-ekle", f"{kisi} | kod: {kod}")
        except Exception as e:
            print(f"kara log: {e}")
    except Exception as e:
        print(f"kara_ekle: {e}")
        try:
            await kara_yanit(interaction, f"Hata: {e}")
        except Exception:
            pass


@kara_group.command(name="liste-cikar", description="Kişiyi kara listeden çıkarır")
@app_commands.describe(kisi="Roblox kullanıcı adı")
async def kara_cikar(interaction: discord.Interaction, kisi: str):
    try:
        if not kara_kontrol(interaction):
            await kara_yanit(interaction, "Bu komut yalnızca kara liste kanalında ve yetkili rolde kullanılabilir.")
            return
        if not await _kara_defer(interaction):
            return
        kara_veri["kisiler"] = [x for x in kara_veri["kisiler"] if x["isim"].casefold() != kisi.casefold()]
        kara_kaydet()
        try:
            await kara_liste_guncelle(interaction.guild, interaction.guild.get_channel(KARA_LISTE_KANAL_ID))
        except Exception as e:
            print(f"kara_liste_guncelle: {e}")
            await interaction.followup.send(f"{kisi} cikarildi ama kanal mesaji guncellenemedi: {e}", ephemeral=True)
            try:
                await kara_islem_log(interaction, "liste-cikar", kisi)
            except Exception:
                pass
            return
        await interaction.followup.send(f"{kisi} kara listeden çıkarıldı.", ephemeral=True)
        try:
            await kara_islem_log(interaction, "liste-cikar", kisi)
        except Exception as e:
            print(f"kara log: {e}")
    except Exception as e:
        print(f"kara_cikar: {e}")
        try:
            await kara_yanit(interaction, f"Hata: {e}")
        except Exception:
            pass


async def kara_isim_komut(interaction, name, add, kind):
    try:
        if not kara_kontrol(interaction):
            await kara_yanit(interaction, "Bu komut yalnızca kara liste kanalında ve yetkili rolde kullanılabilir.")
            return
        if not await _kara_defer(interaction):
            return
        field = "gruplar"
        if add:
            if name not in kara_veri[field]:
                kara_veri[field].append(name)
        else:
            kara_veri[field] = [x for x in kara_veri[field] if x.casefold() != name.casefold()]
        kara_kaydet()
        try:
            await kara_liste_guncelle(interaction.guild, interaction.guild.get_channel(KARA_LISTE_KANAL_ID))
        except Exception as e:
            print(f"kara_liste_guncelle: {e}")
            await interaction.followup.send(
                f"{kind.title()} {'eklendi' if add else 'çıkarıldı'} ama liste guncellenemedi: {e}",
                ephemeral=True,
            )
            try:
                await kara_islem_log(interaction, f"{kind}-{'ekle' if add else 'cikar'}", name)
            except Exception:
                pass
            return
        await interaction.followup.send(
            f"{kind.title()} {'eklendi' if add else 'çıkarıldı'}: {name}",
            ephemeral=True,
        )
        try:
            await kara_islem_log(interaction, f"{kind}-{'ekle' if add else 'cikar'}", name)
        except Exception as e:
            print(f"kara log: {e}")
    except Exception as e:
        print(f"kara_isim_komut: {e}")
        try:
            await kara_yanit(interaction, f"Hata: {e}")
        except Exception:
            pass


@kara_group.command(name="grup-kamp-ekle", description="Kara listeye grup/kamp ekler")
@app_commands.describe(isim="Grup adı")
async def kara_grup_ekle(interaction: discord.Interaction, isim: str):
    await kara_isim_komut(interaction, isim, True, "grup")


@kara_group.command(name="grup-kamp-cikar", description="Kara listeden grup/kamp çıkarır")
@app_commands.describe(isim="Grup adı")
async def kara_grup_cikar(interaction: discord.Interaction, isim: str):
    await kara_isim_komut(interaction, isim, False, "grup")


class TagActiveButton(discord.ui.Button):
    def __init__(self, end_time, sayi=0):
        self.end_time = end_time
        label = f"🛡️ {sayi}" if sayi else "🛡️"
        super().__init__(
            label=label,
            style=discord.ButtonStyle.primary,
            custom_id=f"tagactive:{int(end_time)}"
        )

    async def callback(self, interaction: discord.Interaction):
        view: TagActiveView = self.view
        if time.time() >= self.end_time:
            self.disabled = True
            try:
                await interaction.response.edit_message(view=view)
            except discord.HTTPException:
                pass
            return
        if not mod_tag_basabilir(interaction.user):
            await gizli_yanit(interaction, "Bu butona yalnızca belirtilen rol basabilir.")
            return
        if interaction.user.id in view.participants:
            await gizli_yanit(interaction, "Zaten katıldın.")
            return
        view.participants.add(interaction.user.id)
        sayi = len(view.participants)
        self.label = f"🛡️ {sayi}"
        try:
            await interaction.response.edit_message(content=view.mesaj_metni(), view=view)
        except discord.HTTPException:
            await gizli_yanit(interaction, "Aktifliğin kaydedildi.")


class TagActiveView(discord.ui.View):
    def __init__(self, end_time, command_user, command_user_name):
        super().__init__(timeout=None)
        self.end_time = end_time
        self.command_user_id = command_user.id if hasattr(command_user, "id") else int(command_user)
        self.command_user_mention = getattr(command_user, "mention", f"<@{self.command_user_id}>")
        self.command_user_name = command_user_name
        self.participants = set()
        self.button = TagActiveButton(end_time, 0)
        self.add_item(self.button)

    def mesaj_metni(self):
        return (
            f"<@&{MOD_TAG_BASMA_ROL_ID}> Bu bir aktiflik testidir aşağıdaki butona basarak aktif olduğunuzu belirtin.\n\n"
            f"**Mod tagini atan:** {self.command_user_mention} (@{self.command_user_name})"
        )


@bot.tree.command(name="mod-tag", description="Belirlenen kanalda süreli aktiflik testi başlatır")
@app_commands.describe(kanal="Aktiflik testinin gönderileceği kanal", sure="Süre (saniye)")
@app_commands.guild_only()
async def mod_tag(interaction: discord.Interaction, kanal: discord.TextChannel, sure: app_commands.Range[int, 5, 86400]):
    if not mod_tag_yetkili(interaction):
        await gizli_yanit(interaction, "Bu komut için yetkin yok.")
        return

    end = time.time() + int(sure)
    kullanici = interaction.user
    view = TagActiveView(end, kullanici, getattr(kullanici, "name", str(kullanici.id)))

    await interaction.response.send_message("Aktiflik testi gönderildi.", ephemeral=True)

    msg = await kanal.send(
        content=view.mesaj_metni(),
        view=view,
        allowed_mentions=discord.AllowedMentions(roles=[discord.Object(id=MOD_TAG_BASMA_ROL_ID)])
    )

    await asyncio.sleep(int(sure))

    view.button.disabled = True
    try:
        await msg.edit(content=view.mesaj_metni(), view=view)
    except discord.HTTPException:
        pass

    mentions = " ".join(f"<@{uid}>" for uid in sorted(view.participants)) or "Kimse butona basmadı."
    report = (
        f"**Mod Tag sonucu** ({kanal.mention})\n"
        f"Süre: {sure} saniye\n"
        f"Başlatan: {view.command_user_mention} (@{view.command_user_name})\n"
        f"Basanlar ({len(view.participants)}):\n{mentions}"
    )

    for uid in {interaction.user.id, BOT_SAHIBI_ID}:
        try:
            user = await bot.fetch_user(uid)
            await user.send(report)
        except (discord.HTTPException, discord.NotFound):
            pass



# =========================
# YOKLAMA SİSTEMİ
# =========================

def yoklama_yetkili_mi(uye):
    return "mod_yoklama" in wl_kapsamlar(uye) or (hasattr(uye, "id") and uye.id == OWNER_ID)

class YoklamaKatilimButton(discord.ui.Button):
    def __init__(self, mid: str):
        super().__init__(
            label="Katıl",
            style=discord.ButtonStyle.success,
            custom_id=f"yoklama:katil:{mid}"
        )
        self.mid = mid

    async def callback(self, interaction: discord.Interaction):
        data = yoklama_veri.get(self.mid)
        if not data or data.get("kapali"):
            await gizli_yanit(interaction, "Bu yoklama kapatılmış.")
            return
        if time.time() >= data.get("bitis", 0):
            await gizli_yanit(interaction, "Yoklama süresi dolmuş.")
            return
        uid = str(interaction.user.id)
        katilanlar = data.setdefault("katilanlar", [])
        if uid in katilanlar:
            await gizli_yanit(interaction, "Zaten katıldın.")
            return
        katilanlar.append(uid)
        yoklama_kaydet()
        view = YoklamaView(self.mid)
        try:
            await interaction.response.edit_message(view=view)
        except discord.HTTPException:
            await gizli_yanit(interaction, "Katılım kaydedildi.")

class YoklamaKapatButton(discord.ui.Button):
    def __init__(self, mid: str):
        super().__init__(
            label="Yoklamayı Kapat",
            style=discord.ButtonStyle.danger,
            custom_id=f"yoklama:kapat:{mid}"
        )
        self.mid = mid

    async def callback(self, interaction: discord.Interaction):
        if not yoklama_yetkili_mi(interaction.user):
            await gizli_yanit(interaction, "Yoklamayı sadece MOD Yoklama yetkisi olanlar kapatabilir.")
            return
        data = yoklama_veri.get(self.mid)
        if not data:
            await gizli_yanit(interaction, "Yoklama bulunamadı.")
            return
        data["kapali"] = True
        yoklama_kaydet()
        view = YoklamaView(self.mid)
        try:
            await interaction.response.edit_message(view=view)
        except discord.HTTPException:
            await gizli_yanit(interaction, "Yoklama kapatıldı.")

class YoklamaView(discord.ui.LayoutView):
    def __init__(self, mid: str):
        super().__init__(timeout=None)
        self.mid = mid
        data = yoklama_veri.get(mid, {})
        katilanlar = data.get("katilanlar", [])
        sayi = len(katilanlar)
        sure_dk = data.get("sure_dk", 0)
        bitis = data.get("bitis", 0)
        kapali = data.get("kapali", False)
        baslik = data.get("baslik", "Moderatör Ekibi Yoklaması")
        katilim_notu = data.get("katilim", "")

        liste = []
        for i, uid in enumerate(katilanlar, 1):
            liste.append(f"{i}. <@{uid}>")
        liste_metin = "\n".join(liste) if liste else "Henüz kimse katılmadı."

        durum = "Kapalı" if kapali or time.time() >= bitis else "Açık"
        renk = discord.Color.red() if durum == "Kapalı" else discord.Color.green()

        metinler = [
            discord.ui.TextDisplay(f"# {baslik}"),
            discord.ui.TextDisplay(f"**Süre:** {sure_dk} dakika\n**Bitiş:** <t:{int(bitis)}:R>\n**Durum:** {durum}"),
        ]
        if katilim_notu:
            metinler.append(discord.ui.TextDisplay(f"**Katılım notu:** {katilim_notu}"))
        metinler.append(discord.ui.Separator())
        metinler.append(discord.ui.TextDisplay(f"**Katılanlar ({sayi})**\n{liste_metin}"))

        container = discord.ui.Container(*metinler, accent_colour=renk)
        self.add_item(container)

        if not kapali and time.time() < bitis:
            self.add_item(discord.ui.ActionRow(
                YoklamaKatilimButton(mid),
                YoklamaKapatButton(mid)
            ))
        else:
            self.add_item(discord.ui.ActionRow(YoklamaKapatButton(mid)))

@bot.tree.command(name="yoklama", description="Yoklama başlatır (MOD Yoklama yetkisi gerekir)")
@app_commands.describe(
    sure="Süre (dakika)",
    katilim="İsteğe bağlı katılım notu / açıklama"
)
@app_commands.guild_only()
async def slash_yoklama(
    interaction: discord.Interaction,
    sure: app_commands.Range[int, 1, 1440],
    katilim: str = None
):
    if not yoklama_yetkili_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanmak için MOD Yoklama yetkisine ihtiyacın var.")
        return

    bitis = time.time() + int(sure) * 60
    # Geçici id, mesaj gönderildikten sonra gerçek message id ile değiştirilecek
    temp_id = f"tmp_{int(time.time()*1000)}_{interaction.user.id}"
    yoklama_veri[temp_id] = {
        "baslik": "Moderatör Ekibi Yoklaması",
        "sure_dk": int(sure),
        "bitis": bitis,
        "katilim": (katilim or "").strip(),
        "katilanlar": [],
        "kapali": False,
        "kanal_id": interaction.channel_id,
        "baslatan": interaction.user.id,
    }
    yoklama_kaydet()

    view = YoklamaView(temp_id)
    await interaction.response.send_message(view=view)
    msg = await interaction.original_response()

    # Gerçek message id'ye taşı
    real_id = str(msg.id)
    yoklama_veri[real_id] = yoklama_veri.pop(temp_id)
    yoklama_veri[real_id]["message_id"] = msg.id
    yoklama_kaydet()

    # View custom_id'lerini gerçek id ile yenile
    new_view = YoklamaView(real_id)
    try:
        await msg.edit(view=new_view)
    except discord.HTTPException:
        pass

    bot.add_view(new_view)

    async def otomatik_kapat(mid=real_id, sn=int(sure)*60):
        await asyncio.sleep(sn)
        data = yoklama_veri.get(mid)
        if not data or data.get("kapali"):
            return
        data["kapali"] = True
        yoklama_kaydet()
        kanal = bot.get_channel(data.get("kanal_id"))
        if kanal and data.get("message_id"):
            try:
                m = await kanal.fetch_message(data["message_id"])
                await m.edit(view=YoklamaView(mid))
            except discord.HTTPException:
                pass
    asyncio.create_task(otomatik_kapat())


# =========================
# MESAİ SIFIRLA
# =========================

@bot.tree.command(name="mesai-sifirla", description="Mesai süresini sıfırlar (isteğe bağlı kişi/süre)")
@app_commands.describe(
    kisi="Boş bırakılırsa herkesin mesaisi sıfırlanır",
    sure="İsteğe bağlı süre (örn: 1sa 27dk 30sn). Doluysa bu süre yazılır."
)
@app_commands.guild_only()
async def slash_mesai_sifirla(
    interaction: discord.Interaction,
    kisi: discord.Member = None,
    sure: str = None
):
    if not await mesai_yonetici_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    hedef_saniye = None
    if sure and sure.strip():
        hedef_saniye = sure_ayristir(sure)
        if hedef_saniye <= 0:
            await gizli_yanit(interaction, "Süre okunamadı. Örnek: 1sa 27dk 30sn")
            return

    if kisi is not None:
        uid = str(kisi.id)
        k = mesai_kisi(uid)
        if hedef_saniye is not None:
            # Aktif mesaiyi bitirip toplamı hedefe ayarla
            if k.get("baslangic"):
                mesai_bitir_durum(uid, time.time())
                k = mesai_kisi(uid)
            k["toplam"] = int(hedef_saniye)
            k["baslangic"] = None
            k["sonraki"] = 0
            k["hatirlatici"] = None
            mesai_kaydet()
            await gizli_yanit(
                interaction,
                f"{kisi.mention} mesaisi {sure_yaz(hedef_saniye)} olarak ayarlandı."
            )
            await mesai_log(
                f"Mesai ayarlandı: {kisi.mention} → {sure_yaz(hedef_saniye)} (by {interaction.user.mention})",
                discord.Color.orange()
            )
        else:
            if k.get("baslangic"):
                mesai_bitir_durum(uid, time.time())
                k = mesai_kisi(uid)
            k["toplam"] = 0
            k["baslangic"] = None
            k["sonraki"] = 0
            k["hatirlatici"] = None
            mesai_kaydet()
            await gizli_yanit(interaction, f"{kisi.mention} mesaisi sıfırlandı.")
            await mesai_log(
                f"Mesai sıfırlandı: {kisi.mention} (by {interaction.user.mention})",
                discord.Color.orange()
            )
    else:
        # Herkes
        for uid, k in list(mesai_verisi["kullanicilar"].items()):
            if k.get("baslangic"):
                mesai_bitir_durum(uid, time.time())
                k = mesai_kisi(uid)
            if hedef_saniye is not None:
                k["toplam"] = int(hedef_saniye)
            else:
                k["toplam"] = 0
            k["baslangic"] = None
            k["sonraki"] = 0
            k["hatirlatici"] = None
        mesai_kaydet()
        if hedef_saniye is not None:
            await gizli_yanit(
                interaction,
                f"Herkesin mesaisi {sure_yaz(hedef_saniye)} olarak ayarlandı."
            )
            await mesai_log(
                f"Tüm mesailer ayarlandı → {sure_yaz(hedef_saniye)} (by {interaction.user.mention})",
                discord.Color.orange()
            )
        else:
            await gizli_yanit(interaction, "Herkesin mesaisi sıfırlandı.")
            await mesai_log(
                f"Tüm mesailer sıfırlandı (by {interaction.user.mention})",
                discord.Color.orange()
            )



# ---------------- Yalnızca bot sahibinin kullanabildiği /rol ver ve /rol al ----------------
rol_group = app_commands.Group(name="rol", description="Bot sahibine özel rol yönetimi", guild_only=True)
bot.tree.add_command(rol_group)


async def rol_komut_logu(guild, islemci, hedef, roller, islem):
    """Bot sahibi /rol komutlarıyla yapılan değişiklikleri rol log kanalına yollar."""
    kanal = guild.get_channel(ROL_LOG_KANAL_ID)
    if kanal is None:
        try:
            kanal = await bot.fetch_channel(ROL_LOG_KANAL_ID)
        except (discord.HTTPException, discord.NotFound, discord.Forbidden):
            return

    rol_listesi = list(roller)
    if not rol_listesi:
        return

    simdi = int(time.time())
    renk = discord.Color.gold() if islem == "Verildi" else discord.Color.orange()
    embed = discord.Embed(
        title=f"Rol Log — {islem}",
        description=(
            f"**İşlemi yapan:** {islemci.mention} (`{islemci.id}`)\n"
            f"**Hedef üye:** {hedef.mention} (`{hedef.id}`)\n"
            f"**Roller ({len(rol_listesi)}):** "
            + ", ".join(rol.mention for rol in rol_listesi)
            + f"\n**Saat:** <t:{simdi}:F> (<t:{simdi}:R>)"
        ),
        color=renk,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )
    try:
        await kanal.send(
            embed=embed,
            allowed_mentions=discord.AllowedMentions.none()
        )
    except discord.HTTPException as e:
        print(f"Rol komut logu gönderilemedi: {e}")


@rol_group.command(name="ver", description="Bir üyeye rol verir (yalnızca bot sahibi)")
@app_commands.describe(uye="Rol verilecek üye", rol="Verilecek rol")
async def rol_ver_sahip(interaction: discord.Interaction, uye: discord.Member, rol: discord.Role):
    if interaction.user.id != OWNER_ID:
        await gizli_yanit(interaction, "Bu komutu yalnızca bot sahibi kullanabilir.")
        return
    bot_member = interaction.guild.me
    if bot_member is None or rol >= bot_member.top_role:
        await gizli_yanit(interaction, "Botun en yüksek rolünden yüksek veya eşit rol verilemez.")
        return
    try:
        await uye.add_roles(rol, reason=f"Bot sahibi komutu: {interaction.user}")
        await rol_komut_logu(interaction.guild, interaction.user, uye, [rol], "Verildi")
        await gizli_yanit(interaction, f"{uye.mention} üyesine {rol.mention} rolü verildi.")
    except discord.HTTPException as e:
        await gizli_yanit(interaction, f"Rol verilemedi: {e}")

@rol_group.command(name="al", description="Bir üyeden rol alır (yalnızca bot sahibi)")
@app_commands.describe(uye="Rolü alınacak üye", rol="Alınacak rol")
async def rol_al_sahip(interaction: discord.Interaction, uye: discord.Member, rol: discord.Role):
    if interaction.user.id != OWNER_ID:
        await gizli_yanit(interaction, "Bu komutu yalnızca bot sahibi kullanabilir.")
        return
    bot_member = interaction.guild.me
    if bot_member is None or rol >= bot_member.top_role:
        await gizli_yanit(interaction, "Botun en yüksek rolünden yüksek veya eşit rol alınamaz.")
        return
    try:
        await uye.remove_roles(rol, reason=f"Bot sahibi komutu: {interaction.user}")
        await rol_komut_logu(interaction.guild, interaction.user, uye, [rol], "Alındı")
        await gizli_yanit(interaction, f"{uye.mention} üyesinden {rol.mention} rolü alındı.")
    except discord.HTTPException as e:
        await gizli_yanit(interaction, f"Rol alınamadı: {e}")




class TopluRolSecim(discord.ui.RoleSelect):
    def __init__(self, uye: discord.Member, islem: str):
        super().__init__(
            placeholder="Verilecek / alınacak rolleri seç (en fazla 25)",
            min_values=1,
            max_values=25,
            row=0
        )
        self.uye = uye
        self.islem = islem

    async def callback(self, interaction: discord.Interaction):
        if interaction.user.id != OWNER_ID:
            await gizli_yanit(interaction, "Bu işlemi yalnızca bot sahibi kullanabilir.")
            return

        bot_member = interaction.guild.me
        if bot_member is None:
            await gizli_yanit(interaction, "Bot üyesi bilgisi alınamadı.")
            return

        secilenler = list(self.values)
        uygun = [
            rol for rol in secilenler
            if not rol.is_default()
            and not rol.managed
            and rol < bot_member.top_role
        ]
        uygun_idler = {rol.id for rol in uygun}
        uygun_olmayan = [rol for rol in secilenler if rol.id not in uygun_idler]

        if not uygun:
            await gizli_yanit(
                interaction,
                "Seçilen rollerin hiçbiri verilebilir/alınabilir durumda değil. "
                "Botun rolünden yüksek/eşit, @everyone veya entegrasyon rolleri seçilemez."
            )
            return

        try:
            if self.islem == "ver":
                await self.uye.add_roles(
                    *uygun,
                    reason=f"Bot sahibi toplu rol verme: {interaction.user}"
                )
                eylem = "verildi"
            else:
                await self.uye.remove_roles(
                    *uygun,
                    reason=f"Bot sahibi toplu rol alma: {interaction.user}"
                )
                eylem = "alındı"

            await rol_komut_logu(
                interaction.guild,
                interaction.user,
                self.uye,
                uygun,
                "Verildi" if self.islem == "ver" else "Alındı"
            )
            isimler = ", ".join(rol.name for rol in uygun)
            mesaj = f"{self.uye.mention} üyesine {len(uygun)} rol {eylem}: {isimler}"
            if uygun_olmayan:
                mesaj += (
                    "\n\nAtlanan roller: "
                    + ", ".join(rol.name for rol in uygun_olmayan)
                    + "\n(Bot rol hiyerarşisi veya yönetilen rol kısıtlaması.)"
                )
            await gizli_yanit(interaction, mesaj)
            self.view.stop()
        except discord.Forbidden:
            await gizli_yanit(interaction, "Discord izin vermedi. Botun Rolleri Yönet iznini ve rol sıralamasını kontrol et.")
        except discord.HTTPException as e:
            await gizli_yanit(interaction, f"Toplu rol işlemi başarısız: {e}")


class TopluRolView(discord.ui.View):
    def __init__(self, uye: discord.Member, islem: str):
        super().__init__(timeout=180)
        self.add_item(TopluRolSecim(uye, islem))


@rol_group.command(name="ver-toplu", description="Bir üyeye seçtiğin birden fazla rolü verir (yalnızca bot sahibi)")
@app_commands.describe(uye="Rollerin verileceği üye")
async def rol_ver_toplu_sahip(interaction: discord.Interaction, uye: discord.Member):
    if interaction.user.id != OWNER_ID:
        await gizli_yanit(interaction, "Bu komutu yalnızca bot sahibi kullanabilir.")
        return
    await interaction.response.send_message(
        f"{uye.mention} üyesine verilecek rolleri seç:",
        view=TopluRolView(uye, "ver"),
        ephemeral=True
    )


@rol_group.command(name="al-toplu", description="Bir üyeden seçtiğin birden fazla rolü alır (yalnızca bot sahibi)")
@app_commands.describe(uye="Rollerin alınacağı üye")
async def rol_al_toplu_sahip(interaction: discord.Interaction, uye: discord.Member):
    if interaction.user.id != OWNER_ID:
        await gizli_yanit(interaction, "Bu komutu yalnızca bot sahibi kullanabilir.")
        return
    await interaction.response.send_message(
        f"{uye.mention} üyesinden alınacak rolleri seç:",
        view=TopluRolView(uye, "al"),
        ephemeral=True
    )


# =========================
# ROL LOG SİSTEMİ
# =========================

@bot.event
async def on_member_update(before: discord.Member, after: discord.Member):
    if before.guild.id != GUILD_ID:
        return

    onceki = {r.id for r in before.roles}
    sonraki = {r.id for r in after.roles}
    eklenen = (sonraki - onceki) & ROL_LOG_ROLLER
    alinan = (onceki - sonraki) & ROL_LOG_ROLLER
    if not eklenen and not alinan:
        return

    kanal = after.guild.get_channel(ROL_LOG_KANAL_ID)
    if kanal is None:
        try:
            kanal = await bot.fetch_channel(ROL_LOG_KANAL_ID)
        except discord.HTTPException:
            return

    islemci = None
    sebeb = None
    try:
        async for entry in after.guild.audit_logs(
            limit=8, action=discord.AuditLogAction.member_role_update
        ):
            if entry.target and entry.target.id == after.id:
                islemci = entry.user
                sebeb = entry.reason
                break
    except discord.HTTPException:
        pass

    # Botun kendi rol islemlerini loglama (SS onay vb.)
    if islemci is not None and bot.user is not None and islemci.id == bot.user.id:
        return

    now = int(time.time())
    islemci_txt = (
        f"{islemci.mention} (@{getattr(islemci, 'name', '?')})"
        if islemci else "Bilinmiyor"
    )
    hedef_txt = f"{after.mention} (@{after.name})"
    sebeb_txt = sebeb if sebeb else "Belirtilmedi"

    async def log_gonder(baslik, rol_id, renk, veren_etiket, alan_etiket):
        rol = after.guild.get_role(rol_id)
        rol_adi = rol.name if rol else str(rol_id)
        view = discord.ui.LayoutView()
        view.add_item(discord.ui.Container(
            discord.ui.TextDisplay(f"## {baslik}"),
            discord.ui.TextDisplay(
                f"**{veren_etiket}:** {islemci_txt}\n"
                f"**{alan_etiket}:** {hedef_txt}\n"
                f"**Rol:** {rol_adi}\n"
                f"**Sebep:** {sebeb_txt}\n"
                f"**Saat:** <t:{now}:F> (<t:{now}:R>)"
            ),
            accent_colour=renk
        ))
        try:
            await kanal.send(view=view, allowed_mentions=discord.AllowedMentions.none())
        except discord.HTTPException:
            pass

    for rid in eklenen:
        await log_gonder(
            "Rol Log — Verildi",
            rid,
            discord.Color.gold(),
            "Rolü veren",
            "Rol verilen",
        )

    for rid in alinan:
        await log_gonder(
            "Rol Log — Alındı",
            rid,
            discord.Color.orange(),
            "Rolü alan",
            "Rolden çıkarılan",
        )



# =========================
# /roller
# =========================

ROLLER_SAYFA_BOYUTU = 15


def _rol_renk(rol: discord.Role):
    try:
        return rol.colour if rol.colour.value else discord.Color.blurple()
    except Exception:
        return discord.Color.blurple()


def _rol_izin_ozet(rol: discord.Role) -> str:
    p = rol.permissions
    if p.administrator:
        return "Yönetici (tüm yetkiler)"
    eslesme = [
        (p.manage_guild, "Sunucuyu Yönet"),
        (p.manage_roles, "Rolleri Yönet"),
        (p.manage_channels, "Kanalları Yönet"),
        (p.kick_members, "Kick"),
        (p.ban_members, "Ban"),
        (p.moderate_members, "Timeout"),
        (p.manage_messages, "Mesajları Yönet"),
        (p.mention_everyone, "Everyone Etiket"),
        (p.manage_nicknames, "İsimleri Yönet"),
        (p.view_audit_log, "Denetim Kaydı"),
    ]
    onemli = [ad for var, ad in eslesme if var]
    return ", ".join(onemli) if onemli else "Özel yetki yok / standart"


def _roller_satirlari(roller, sayfa: int, sayfa_boyutu: int = ROLLER_SAYFA_BOYUTU):
    toplam = len(roller)
    toplam_sayfa = max(1, (toplam + sayfa_boyutu - 1) // sayfa_boyutu)
    sayfa = max(0, min(sayfa, toplam_sayfa - 1))
    bas = sayfa * sayfa_boyutu
    dilim = roller[bas:bas + sayfa_boyutu]
    satirlar = []
    for i, r in enumerate(dilim, bas + 1):
        sayi = len(r.members)
        satirlar.append(f"`{i}.` {r.mention} — **{sayi}** üye · sıra `{r.position}`")
    metin = "\n".join(satirlar) if satirlar else "Rol yok."
    return metin, sayfa, toplam_sayfa, toplam


class RollerSayfaButton(discord.ui.Button):
    def __init__(self, label: str, hedef: str, disabled: bool = False):
        super().__init__(
            label=label,
            style=discord.ButtonStyle.secondary,
            disabled=disabled,
        )
        self.hedef = hedef  # first | prev | next | last

    async def callback(self, interaction: discord.Interaction):
        view: "RollerListeView" = self.view
        if interaction.user.id != view.owner_id:
            await gizli_yanit(interaction, "Bu paneli sadece komutu kullanan kişi çevirebilir.")
            return
        if self.hedef == "first":
            view.sayfa = 0
        elif self.hedef == "prev":
            view.sayfa = max(0, view.sayfa - 1)
        elif self.hedef == "next":
            view.sayfa = min(view.toplam_sayfa - 1, view.sayfa + 1)
        elif self.hedef == "last":
            view.sayfa = view.toplam_sayfa - 1
        view.yeniden_kur()
        await interaction.response.edit_message(view=view)


class RollerListeView(discord.ui.LayoutView):
    def __init__(self, guild_name: str, roller, owner_id: int, sayfa: int = 0):
        super().__init__(timeout=300)
        self.guild_name = guild_name
        self.roller = roller
        self.owner_id = owner_id
        self.sayfa = sayfa
        self.toplam_sayfa = 1
        self.yeniden_kur()

    def yeniden_kur(self):
        self.clear_items()
        metin, sayfa, toplam_sayfa, toplam = _roller_satirlari(self.roller, self.sayfa)
        self.sayfa = sayfa
        self.toplam_sayfa = toplam_sayfa

        self.add_item(discord.ui.Container(
            discord.ui.TextDisplay(f"## Roller — {self.guild_name}"),
            discord.ui.TextDisplay(
                f"Toplam **{toplam}** rol (everyone hariç)\n"
                f"Sayfa **{sayfa + 1}/{toplam_sayfa}** · Detay: `/roller rol:@Rol`"
            ),
            discord.ui.Separator(),
            discord.ui.TextDisplay(metin),
            accent_colour=discord.Color.blurple()
        ))

        ilk = toplam_sayfa <= 1 or sayfa == 0
        son = toplam_sayfa <= 1 or sayfa >= toplam_sayfa - 1
        self.add_item(discord.ui.ActionRow(
            RollerSayfaButton("İlk", "first", disabled=ilk),
            RollerSayfaButton("Önceki", "prev", disabled=ilk),
            RollerSayfaButton("Sonraki", "next", disabled=son),
            RollerSayfaButton("Son", "last", disabled=son),
        ))


@bot.tree.command(
    name="roller",
    description="Rol bilgisi ve o roldeki üyeleri gösterir"
)
@app_commands.describe(rol="İsteğe bağlı: bilgisi alınacak rol")
@app_commands.guild_only()
async def slash_roller(
    interaction: discord.Interaction,
    rol: discord.Role = None,
):
    guild = interaction.guild
    if guild is None:
        await gizli_yanit(interaction, "Bu komut sadece sunucuda kullanılır.")
        return

    await interaction.response.defer(ephemeral=False)

    if not guild.chunked:
        try:
            await guild.chunk(cache=True)
        except discord.HTTPException:
            pass

    if rol is None:
        roller = sorted(guild.roles, key=lambda r: r.position, reverse=True)
        roller = [r for r in roller if r != guild.default_role]
        view = RollerListeView(guild.name, roller, interaction.user.id, sayfa=0)
        await interaction.followup.send(view=view, ephemeral=False)
        return

    uyeler = sorted(rol.members, key=lambda m: (m.display_name or m.name).casefold())
    sayi = len(uyeler)

    liste = []
    for i, m in enumerate(uyeler[:50], 1):
        liste.append(f"{i}. {m.mention} (`{m.name}`)")
    liste_metin = "\n".join(liste) if liste else "Bu rolde kimse yok."
    if sayi > 50:
        liste_metin += f"\n\n_... ve {sayi - 50} kişi daha_"

    olusturma = f"<t:{int(rol.created_at.timestamp())}:D>"
    hoist = "Evet" if rol.hoist else "Hayır"
    mentionable = "Evet" if rol.mentionable else "Hayır"
    managed = "Evet (bot/entegrasyon)" if rol.managed else "Hayır"
    renk_hex = f"#{rol.colour.value:06X}" if rol.colour.value else "Varsayılan"

    view = discord.ui.LayoutView()
    view.add_item(discord.ui.Container(
        discord.ui.TextDisplay(f"## Rol: {rol.name}"),
        discord.ui.TextDisplay(
            f"**Rol:** {rol.mention}\n"
            f"**ID:** `{rol.id}`\n"
            f"**Üye sayısı:** **{sayi}**\n"
            f"**Pozisyon:** `{rol.position}`\n"
            f"**Renk:** `{renk_hex}`\n"
            f"**Ayrı göster:** {hoist}\n"
            f"**Etiketlenebilir:** {mentionable}\n"
            f"**Yönetilen:** {managed}\n"
            f"**Oluşturulma:** {olusturma}\n"
            f"**Önemli yetkiler:** {_rol_izin_ozet(rol)}"
        ),
        discord.ui.Separator(),
        discord.ui.TextDisplay(f"**Üyeler ({min(sayi, 50)}/{sayi})**\n{liste_metin}"),
        accent_colour=_rol_renk(rol)
    ))
    await interaction.followup.send(view=view, ephemeral=False)



# =========================
# /sunucular
# =========================

SUNUCULAR_YETKILI_ROL_ID = 1261812259852910622

# (isim, link) — uzun isim üste (ters uzunluk sıralaması komutta yapılır)
SUNUCU_LISTESI = {
    "Branş Sunucuları": [
        ("Tayyare Bölüğü", "https://discord.gg/sDYA3HMFEB"),
        ("Bahriye Nazırlığı", "https://discord.gg/UUHnd677cf"),
        ("Harekat Ordusu", "https://discord.gg/Stnv42Ft3y"),
        ("Zaptiye Amirliği", "https://discord.gg/2bHdrRP6r2"),
        ("Teşkilatı İnzibat", "https://discord.gg/UhXExk3YAU"),
        ("Sınır Muhafızları", "https://discord.gg/3FGuUW7tMW"),
        ("Gölge Muhafızları", "https://discord.gg/9RqMMq2Amn"),
    ],
    "Kurum Sunucuları": [
        ("Genel Branş Komutanlıgı", "https://discord.gg/PrFesDbMEC"),
        ("Ministry of Foreign Affairs", "https://discord.gg/H4r5Xy6kVw"),
        ("Subay Akademisi", "https://discord.gg/dcWTpNsVsr"),
        ("Astsubay Akademisi", "https://discord.gg/kQr5dZ4BZf"),
        ("Yüksek İdare", "https://discord.gg/peEHggyCAz"),
        ("Sürücü Mektebi", "https://discord.gg/WZCSH6e5eN"),
        ("Moderatör Ekibi", "https://discord.gg/ExCh64TxFR"),
        ("Hukuk Mektebi", "https://discord.gg/mwt2HqTHrs"),
        ("Hakikat Nazırlığı", "https://discord.gg/mNYVaFThmq"),
        ("Harbiye Nezâreti", "https://discord.gg/E4cgATdFQg"),
        ("Genel Tim Komutanlığı", "https://discord.gg/mJ89DPy9a8"),
        ("Başbakanlık", "https://discord.gg/PHbzXAdqfs"),
        ("Adliye Nezareti", "https://discord.gg/Y9rHDst2Gz"),
    ],
    "Tim & Yan Sunucular": [
        ("Harekat Koruma Birliği", "https://discord.gg/ZMZgQceUr"),
        ("Tayyare Hava-yı İntizam", "https://discord.gg/TcX3nzDDB"),
        ("Tayyare Gösteri Filosu", "https://discord.gg/4BrWdwU48"),
        ("Topçu Alayı", "https://discord.gg/vXaybhwN2"),
        ("Müstahfız Timi", "https://discord.gg/8F3umXHy"),
        ("Bahriye Donanma Birliği", "https://discord.gg/RAGXkd9PS"),
        ("Bahriye Nizam Tugayı", "https://discord.gg/YjJNDEAwZ"),
        ("Arşiv Başkanlığı", "https://discord.gg/Ktprtwzbf"),
        ("K.A.L.E", "https://discord.gg/nU7JPVy2t"),
        ("Teşkilat-ı İnzibat Akademisi", "https://discord.gg/38Npu6bJf"),
        ("Moderatör Ekibi Akademisi", "https://discord.gg/3JendGKeZ"),
        ("Yüce Karargah", "https://discord.gg/ZhfUWNBGQ"),
        ("Hanedan Muhafızları", "https://discord.gg/k5rxW9gV5"),
        ("Hanedan Muhafızları Akademisi", "https://discord.gg/uWr4h2Pb3"),
    ],
}

ORANGE_ARROW = "<:orange_arrow:1502060177581412522>"


def sunucular_alanlari():
    """Her kategori icin (baslik, metin) — isimler uzunluga gore (uzun ustte)."""
    sonuc = []
    for baslik, liste in SUNUCU_LISTESI.items():
        sirali = sorted(liste, key=lambda x: len(x[0]), reverse=True)
        satirlar = [f"{ORANGE_ARROW} [{isim}]({link})" for isim, link in sirali]
        sonuc.append((baslik, "\n".join(satirlar)))
    return sonuc


def sunucular_yetkili(uye):
    if getattr(uye, "id", None) == OWNER_ID:
        return True
    return any(r.id == SUNUCULAR_YETKILI_ROL_ID for r in getattr(uye, "roles", []))


@bot.tree.command(name="sunucular", description="Branş / kurum / tim sunucu listesini gönderir")
@app_commands.guild_only()
async def slash_sunucular(interaction: discord.Interaction):
    if not sunucular_yetkili(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return

    now = datetime.datetime.now(datetime.timezone.utc)
    embeds = []
    for i, (baslik, metin) in enumerate(sunucular_alanlari()):
        if i == 0:
            emb = discord.Embed(
                title="Sunucu Listesi",
                description=f"**{baslik}**\n{metin}",
                color=discord.Color.orange(),
            )
        else:
            emb = discord.Embed(
                description=f"**{baslik}**\n{metin}",
                color=discord.Color.orange(),
            )
        embeds.append(emb)

    if embeds:
        embeds[-1].set_footer(text=f"İsteyen: {interaction.user}")
        embeds[-1].timestamp = now

    await interaction.response.send_message(embeds=embeds, ephemeral=False)




# =========================
# LIKE FAVORI / SS ONAY
# =========================

class SsOnayButton(discord.ui.Button):
    def __init__(self, ss_id: str):
        super().__init__(
            label="Onayla",
            style=discord.ButtonStyle.success,
            custom_id=f"ss:onay:{ss_id}"
        )
        self.ss_id = ss_id

    async def callback(self, interaction: discord.Interaction):
        if not any(r.id == SS_YETKILI_ROL_ID for r in getattr(interaction.user, "roles", [])):
            await gizli_yanit(interaction, "Bu işlem için Like Favori Yetkilisi rolün yok.")
            return
        data = ss_veri.get(self.ss_id)
        if not data or data.get("bitti"):
            await gizli_yanit(interaction, "Bu SS kaydı bulunamadı veya işlenmiş.")
            return

        data["bitti"] = True
        ss_kaydet()

        guild = interaction.guild
        member = guild.get_member(int(data["user_id"])) if guild else None
        if member is None and guild:
            try:
                member = await guild.fetch_member(int(data["user_id"]))
            except discord.HTTPException:
                member = None

        if member:
            rol = guild.get_role(SS_VERILECEK_ROL_ID)
            if rol:
                try:
                    await member.add_roles(rol, reason=f"Like Favori SS onay — {interaction.user}")
                except discord.HTTPException as e:
                    print(f"SS rol verilemedi: {e}")

        # SS fotografinda onay emojisi
        if guild and data.get("channel_id") and data.get("ss_message_id"):
            try:
                ss_ch = guild.get_channel(int(data["channel_id"]))
                if ss_ch is None:
                    ss_ch = await bot.fetch_channel(int(data["channel_id"]))
                ss_msg = await ss_ch.fetch_message(int(data["ss_message_id"]))
                for emoji in ("✅", "👍"):
                    try:
                        await ss_msg.add_reaction(emoji)
                        break
                    except discord.HTTPException:
                        continue
            except discord.HTTPException as e:
                print(f"SS emoji eklenemedi: {e}")

        try:
            await interaction.message.delete()
        except discord.HTTPException:
            pass

        log_ch = None
        if guild:
            log_ch = guild.get_channel(SS_LOG_KANAL_ID)
            if log_ch is None:
                try:
                    log_ch = await bot.fetch_channel(SS_LOG_KANAL_ID)
                except discord.HTTPException:
                    log_ch = None
        if log_ch:
            try:
                await log_ch.send(
                    f"{interaction.user.mention} isimli yetkili <@{data['user_id']}> isimli kişinin Like Favori dosyasını **kabul etti**."
                )
            except discord.HTTPException as e:
                print(f"SS log hatasi: {e}")

        try:
            if not interaction.response.is_done():
                await interaction.response.send_message("SS onaylandı, rol verildi.", ephemeral=True)
        except discord.HTTPException:
            pass


class SsRedButton(discord.ui.Button):
    def __init__(self, ss_id: str):
        super().__init__(
            label="Reddet",
            style=discord.ButtonStyle.danger,
            custom_id=f"ss:red:{ss_id}"
        )
        self.ss_id = ss_id

    async def callback(self, interaction: discord.Interaction):
        if not any(r.id == SS_YETKILI_ROL_ID for r in getattr(interaction.user, "roles", [])):
            await gizli_yanit(interaction, "Bu işlem için Like Favori Yetkilisi rolün yok.")
            return
        data = ss_veri.get(self.ss_id)
        if not data or data.get("bitti"):
            await gizli_yanit(interaction, "Bu SS kaydı bulunamadı veya işlenmiş.")
            return

        data["bitti"] = True
        ss_kaydet()

        guild = interaction.guild
        ch = None
        if guild and data.get("channel_id"):
            ch = guild.get_channel(int(data["channel_id"]))
        if ch and data.get("ss_message_id"):
            try:
                msg = await ch.fetch_message(int(data["ss_message_id"]))
                await msg.delete()
            except discord.HTTPException:
                pass

        try:
            await interaction.message.delete()
        except discord.HTTPException:
            pass

        log_ch = None
        if guild:
            log_ch = guild.get_channel(SS_LOG_KANAL_ID)
            if log_ch is None:
                try:
                    log_ch = await bot.fetch_channel(SS_LOG_KANAL_ID)
                except discord.HTTPException:
                    log_ch = None
        if log_ch:
            try:
                await log_ch.send(
                    f"{interaction.user.mention} isimli yetkili <@{data['user_id']}> isimli kişinin Like Favori dosyasını **reddetti**."
                )
            except discord.HTTPException as e:
                print(f"SS log hatasi: {e}")

        # SS atan kisiye DM
        try:
            uye = await bot.fetch_user(int(data["user_id"]))
            await uye.send(
                f"{interaction.user.mention} adlı yetkili Like Favori SS'inizi **reddetti**.\n"
                f"Oyuna like atıp favorilere aldığınızdan emin olup **güncel bir SS** ile tekrardan deneyin."
            )
        except Exception as e:
            print(f"SS red DM hatasi: {e}")

        try:
            if not interaction.response.is_done():
                await interaction.response.send_message("SS reddedildi ve silindi.", ephemeral=True)
        except discord.HTTPException:
            pass


class SsOnayView(discord.ui.View):
    """Klasik View — V2 Layout yerine daha uyumlu."""
    def __init__(self, ss_id: str, user_id: int = 0):
        super().__init__(timeout=None)
        self.ss_id = ss_id
        self.add_item(SsOnayButton(ss_id))
        self.add_item(SsRedButton(ss_id))


def ss_embed(user_id: int) -> discord.Embed:
    emb = discord.Embed(
        title="Like Favori SS Onay",
        description=(
            f"<@{user_id}> Like Favori Yetkilisi rolüne sahip olan birisi "
            f"SS'inizi onaylarsa **Oyun Like Favori** rolünüz verilecektir. "
            f"Reddedilirse SS'iniz silinip rolünüz verilmeyecektir."
        ),
        color=discord.Color.green(),
    )
    return emb


@bot.listen("on_message")
async def ss_kanal_dinle(message: discord.Message):
    if message.author.bot or not message.guild:
        return
    if message.channel.id != SS_KANAL_ID:
        return
    if message.guild.id != GUILD_ID:
        return
    if not ayar_acik("like_favori"):
        print("SS: like_favori kapali")
        return

    # Sadece dosya; metin-only sil
    if not message.attachments:
        try:
            await message.delete()
            print(f"SS: metin mesaj silindi ({message.author})")
        except discord.HTTPException as e:
            print(f"SS: metin silinemedi (izin?): {e}")
        return

    ss_id = str(message.id)
    ss_veri[ss_id] = {
        "user_id": message.author.id,
        "channel_id": message.channel.id,
        "ss_message_id": message.id,
        "bitti": False,
    }
    ss_kaydet()

    content = f"<@&{SS_YETKILI_ROL_ID}>"
    view = SsOnayView(ss_id, message.author.id)
    try:
        panel = await message.channel.send(
            content=content,
            embed=ss_embed(message.author.id),
            view=view,
            allowed_mentions=discord.AllowedMentions(roles=[discord.Object(id=SS_YETKILI_ROL_ID)])
        )
        ss_veri[ss_id]["panel_message_id"] = panel.id
        ss_kaydet()
        bot.add_view(SsOnayView(ss_id, message.author.id))
        print(f"SS: panel gonderildi msg={ss_id}")
    except discord.HTTPException as e:
        print(f"SS: panel gonderilemedi: {e}")


# =========================
# /komutlar — komut ac/kapa
# =========================

# Her zaman acik kalacak komutlar
KOMUT_KORUNAN = {"komutlar", "kontrol-paneli"}


@bot.tree.interaction_check
async def global_komut_check(interaction: discord.Interaction) -> bool:
    if interaction.type != discord.InteractionType.application_command:
        return True
    cmd = interaction.command
    if cmd is None:
        return True
    ad = cmd.qualified_name
    if ad in KOMUT_KORUNAN or ad.startswith("kara "):
        return True
    if komut_acik(ad):
        return True
    try:
        if interaction.response.is_done():
            await interaction.followup.send("Bu komut şu an **kapalı**.", ephemeral=True)
        else:
            await interaction.response.send_message("Bu komut şu an **kapalı**.", ephemeral=True)
    except discord.HTTPException:
        pass
    return False


class KomutToggleButton(discord.ui.Button):
    def __init__(self, ad: str, acik: bool):
        self.ad = ad
        super().__init__(
            label=f"{ad}: {'Açık' if acik else 'Kapalı'}",
            style=discord.ButtonStyle.success if acik else discord.ButtonStyle.danger
        )

    async def callback(self, interaction: discord.Interaction):
        if not await bot_yonetici_mi(interaction.user):
            await gizli_yanit(interaction, "Yetkin yok.")
            return
        if self.ad in KOMUT_KORUNAN:
            await gizli_yanit(interaction, "Bu komut kapatılamaz.")
            return
        komut_degistir(self.ad)
        await interaction.response.edit_message(view=KomutlarView())


class KomutlarView(discord.ui.LayoutView):
    def __init__(self):
        super().__init__(timeout=300)
        # Bilinen komut listesi
        komutlar = sorted({
            "aktif", "mesai-sistem-baslat", "mesai-sistem-bitir", "mesai-gor", "mesai-sifirla",
            "mod-tag", "yoklama", "roller", "sunucular",
            "kontrol-paneli", "whitelist-panel", "komutlar",
            "kara liste-ekle", "kara liste-cikar", "kara grup-kamp-ekle", "kara grup-kamp-cikar",
            "çekiliş başlat", "çekiliş bitir", "çekiliş yeniden",
        })
        satirlar = []
        for ad in komutlar:
            if ad in KOMUT_KORUNAN:
                durum = "🟢 Açık (kilitli)"
            else:
                durum = "🟢 Açık" if komut_acik(ad) else "🔴 Kapalı"
            satirlar.append(f"`/{ad}` — {durum}")

        self.add_item(discord.ui.Container(
            discord.ui.TextDisplay("## Komutlar"),
            discord.ui.TextDisplay("\n".join(satirlar)),
            discord.ui.Separator(),
            accent_colour=discord.Color.blurple()
        ))

        # Toggle butonlari — sayfa basina max ~8
        toggle_edilebilir = [k for k in komutlar if k not in KOMUT_KORUNAN]
        for i in range(0, min(len(toggle_edilebilir), 12), 3):
            grup = toggle_edilebilir[i:i+3]
            self.add_item(discord.ui.ActionRow(*[
                KomutToggleButton(ad, komut_acik(ad)) for ad in grup
            ]))


@bot.tree.command(name="komutlar", description="Bot komutlarını listeler ve açıp kapatır")
@app_commands.guild_only()
async def slash_komutlar(interaction: discord.Interaction):
    if not await bot_yonetici_mi(interaction.user):
        await gizli_yanit(interaction, "Bu komutu kullanma yetkin yok.")
        return
    await interaction.response.send_message(view=KomutlarView(), ephemeral=True)


if not TOKEN or TOKEN == "YENI_TOKEN_BURAYA":
    raise SystemExit("TOKEN bulunamadi. Render Environment'ta TOKEN degiskenini ayarla.")
bot.run(TOKEN)
