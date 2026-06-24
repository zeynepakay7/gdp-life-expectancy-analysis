import pandas as pd             # Veri analizi ve tablo işlemleri için Pandas kütüphanesini yüklüyoruz.
import matplotlib.pyplot as plt # Grafik çizimi için Matplotlib kütüphanesini yüklüyoruz.
import os                       # Bilgisayardaki dosyaları bulmak/taramak için işletim sistemi aracı.
import sys                      # Kodda hata olursa programı güvenli şekilde durdurmak için gerekli.

# 1. OTOMATİK DOSYA BULMA KISMI 
print("------------------------------------------------")
print("KLASÖR TARANIYOR...")
print(f"Şu anki konum: {os.getcwd()}") # Çalıştığımız klasörün adresini ekrana yazdırır.

tum_dosyalar = os.listdir() # Klasördeki bütün dosyaların ismini listeler.
gdp_dosya_ismi = None       # Başlangıçta GDP dosyasının adını bilmiyoruz 
life_dosya_ismi = None      # Başlangıçta Life dosyasının adını bilmiyoruz 

# Klasördeki her bir dosyayı sırayla kontrol eden döngü:
for dosya in tum_dosyalar:
    ad_lower = dosya.lower() # Büyük/küçük harf hatası olmasın diye dosya adını küçültüyoruz.
    
    # Eğer dosya Python kod dosyasıysa (.py) bunu okumaya çalışma, pas geç.
    if dosya.endswith(".py"): continue
    
    # Dosya isminin içinde "gdp" geçiyorsa, bunu Gelir dosyası olarak kaydet.
    if "gdp" in ad_lower:
        gdp_dosya_ismi = dosya
    
    # Dosya isminin içinde "life" veya "le00" geçiyorsa, bunu Yaşam Süresi dosyası olarak kaydet.
    if "life" in ad_lower or "lİfe" in ad_lower or "LİFE" in dosya or "dyn.le00" in ad_lower:
        life_dosya_ismi = dosya

# Eğer döngü bittiğinde hala dosyaları bulamamışsak hata verip durdur.
if not gdp_dosya_ismi or not life_dosya_ismi:
    print(" HATA: Dosyalar bulunamadı! Klasörü kontrol et.")
    sys.exit() # Programı burada sonlandır.

# Bulunan dosya isimlerini ekrana yaz 
print(f"GDP Dosyası: {gdp_dosya_ismi}")
print(f"Life Dosyası: {life_dosya_ismi}")

# 2. DOSYA OKUMA FONKSİYONU 
def dosya_oku(dosya_yolu):
    try:
        # Dosyayı okurken ilk 4 satırı atla (skiprows=4). 
        # Çünkü World Bank verilerinde ilk 4 satır boş veya gereksiz bilgi içerir.
        df = pd.read_csv(dosya_yolu, skiprows=4)
        
        # Eğer okuyunca 'Country Name' sütunu gelmediyse, belki 4 satır atlamamak gerekiyordur.
        # O zaman normal okumayı deneriz.
        if "Country Name" not in df.columns and "Country Code" not in df.columns:
            return pd.read_csv(dosya_yolu)
        return df
    except:
        # Herhangi bir hata olursa dosyayı düz  okumayı dene.
        return pd.read_csv(dosya_yolu)

# Yukarıdaki fonksiyonu kullanarak dosyaları hafızaya yüklüyoruz.
gdp_df = dosya_oku(gdp_dosya_ismi)
life_df = dosya_oku(life_dosya_ismi)

# 3. VERİ TEMİZLEME VE DÜZENLEME (MELT İŞLEMİ)
def clean_data(df, value_name):
    # Sütunlar arasında sadece sayı olanları (Yılları: "1960", "2020" gibi) bulup listeliyoruz.
    year_cols = [col for col in df.columns if str(col).isdigit()]
    
    # Eğer yıl sütunlarını bulamazsa (bazen 1960.0 gibi gelir), noktaları silip tekrar arar.
    if not year_cols:
         year_cols = [col for col in df.columns if str(col).replace('.','',1).isdigit()]

    # Eğer dosyada "Country Name" sütunu yoksa, ilk sütunu "Country Name" yap.
    if "Country Name" not in df.columns:
        df.rename(columns={df.columns[0]: "Country Name"}, inplace=True)

    # MELT FONKSİYONU : Yılları sütun olmaktan çıkarıp satır haline getirir.
    # Tabloyu "Ülke - Yıl - Değer" formatına çevirir.
    df_long = df.melt(id_vars=["Country Name"],      # Sabit kalacak sütun (Ülke)
                      value_vars=year_cols,          # Eritilecek yıl sütunları
                      var_name="Year",               # Yeni yıl sütununun adı
                      value_name=value_name)         # Değerlerin adı (GDP veya Life)

    # Yıl sütunundaki verileri sayıya çevir.
    df_long["Year"] = df_long["Year"].astype(float).astype(int)
    return df_long

try:
    # Verileri temizle fonksiyonuna gönderip düzenlenmiş hallerini alıyoruz.
    gdp_long = clean_data(gdp_df, "GDP_Per_Capita")
    life_long = clean_data(life_df, "Life_Expectancy")
except Exception as e:
    # Bir hata olursa ekrana yaz.
    print(f"HATA: {e}")
    sys.exit()

#  4. VERİ BİRLEŞTİRME (MERGE) 
# İki tabloyu "Ülke" ve "Yıl" bilgilerine göre birleştiriyoruz.
# how="inner": Sadece her iki tabloda da verisi olan yılları alır (Kesişim).
# dropna(): Boş verileri siler.
final_data = pd.merge(gdp_long, life_long, on=["Country Name", "Year"], how="inner").dropna()
print(f" Toplam {len(final_data)} satır veri hazırlandı.")

#  5. GRAFİK ÇİZİMİ 1 (NORMAL)
plt.figure(figsize=(10, 6)) # Resim boyutunu ayarla.
plt.scatter(final_data["GDP_Per_Capita"], final_data["Life_Expectancy"], 
            alpha=0.5, c='gray', edgecolors='black') # Noktaları çiz (Gri renk).

plt.title("Grafik 1: Gelir ve Yaşam Süresi (Normal Ölçek)", fontsize=14)
plt.xlabel("Kişi Başı Milli Gelir (USD)", fontsize=12)
plt.ylabel("Beklenen Yaşam Süresi (Yıl)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5) # Arkaya kareli ızgara ekle.

# Grafiği dosyaya kaydet 
plt.savefig("Grafik_1_Normal.png", dpi=300, bbox_inches='tight')
print(" 'Grafik_1_Normal.png' kaydedildi.")


# 6. GRAFİK ÇİZİMİ 2 (LOGARİTMİK - ASIL ANALİZ) 
plt.figure(figsize=(10, 6)) # Yeni bir resim başlat.
plt.scatter(final_data["GDP_Per_Capita"], final_data["Life_Expectancy"], 
            alpha=0.6, c='crimson', edgecolors='black') # Noktaları çiz (Kırmızı renk).

plt.title("Grafik 2: Gelir ve Yaşam Süresi (Logaritmik Ölçek)", fontsize=14)
plt.xlabel("Kişi Başı Milli Gelir (USD) - Logaritmik", fontsize=12)
plt.ylabel("Beklenen Yaşam Süresi (Yıl)", fontsize=12)

plt.xscale('log') # X eksenini logaritmik yap (Sıkışmayı açmak için).
plt.grid(True, linestyle='--', alpha=0.7)

# İkinci grafiği kaydet.
plt.savefig("Grafik_2_Logaritmik.png", dpi=300, bbox_inches='tight')
print(" 'Grafik_2_Logaritmik.png' kaydedildi.")

print("\n İŞLEM TAMAM! Klasörüne 2 tane resim eklendi.")
plt.show() # Son grafiği ekrana getir.
