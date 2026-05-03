import discord
from discord.ext import commands
from logic import select_data

# Bot ayarları
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot {bot.user.name} olarak hazır!')

@bot.command()
async def basla(ctx, *, mesaj):
    try:
        # Mesajı parçalara ayırıyoruz: !basla Ortaokul,Matematik,3
        parcalar = [p.strip() for p in mesaj.split(',')]
        
        if len(parcalar) < 3:
            await ctx.send("❌ **Hata:** Lütfen formatı şu şekilde kullan: `!basla Okul,Ders,Gün` (Örn: !Ortaokul,Matematik,3)")
            return

        okul_seviyesi = parcalar[0]
        istenen_ders = parcalar[1]
        kalan_gun = int(parcalar[2])

        # 1. Veritabanından verileri çek (select_data fonksiyonun tüm satırları dönmeli)
        # select_data() şu an 'SELECT ders, calisim FROM ortaokul' döndürüyor olmalı.
        veriler = select_data() 
        
        # 2. Dersin listede olup olmadığını kontrol et
        bulunan_ders = None
        for satir in veriler:
            # satir[0] ders adı, satir[1] çalışım/önem derecesi
            if satir[0].lower() == istenen_ders.lower():
                bulunan_ders = satir
                break

        if not bulunan_ders:
            await ctx.send(f"❌ **Hata:** '{istenen_ders}' dersi veritabanında bulunamadı!")
            return

        # 3. Bilgileri değişkenlere ata
        ders_adi = bulunan_ders[0]
        onem_derecesi = bulunan_ders[1] # 'onemli', 'normal', 'az'

        # 4. Dinamik Tavsiye Oluşturma
        tavsiye = ""
        if kalan_gun <= 3:
            tavsiye = "🚨 **ACİL DURUM:** Sınav çok yakın! "
            if onem_derecesi == "onemli":
                tavsiye += "Bu ders senin için KRİTİK. Hemen sadece en çok çıkan konuların özetlerine odaklan!"
            else:
                tavsiye += "Vaktini verimli kullan, kısa tekrarlar yap ve uykunu al."
        else:
            tavsiye = "📅 **PLANLI ÇALIŞMA:** Vaktin var. "
            if onem_derecesi == "onemli":
                tavsiye += "Dersin önemi yüksek, konuları sindirerek çalış ve bol bol test çöz."
            elif onem_derecesi == "normal":
                tavsiye += "Konu tekrarlarını tamamla ve eksik olduğun yerlere bak."
            else:
                tavsiye += "Genel bir tekrar yeterli olacaktır."

        # 5. Discord'a Yanıt Gönder
        embed = discord.Embed(title=f"🎓 {okul_seviyesi} Sınav Asistanı", color=discord.Color.green())
        embed.add_field(name="Ders", value=ders_adi, inline=True)
        embed.add_field(name="Zorluk/Önem", value=str(onem_derecesi).capitalize(), inline=True)
        embed.add_field(name="Kalan Gün", value=str(kalan_gun), inline=True)
        embed.add_field(name="Yol Haritası", value=tavsiye, inline=False)
        
        await ctx.send(embed=embed)

    except ValueError:
        await ctx.send("⚠️ **Hata:** Gün kısmına sadece sayı girmelisin!")
    except Exception as e:
        print(e)
        await ctx.send("⚠️ **Bir hata oluştu.** Lütfen formatı ve veritabanı bağlantısını kontrol et.")

bot.run("TOKEN_BURAYA")
