# import numpy as np

# # 1. Liste veya aralıklardan array oluşturma
# a = np.array([1, 2, 3, 4, 5])
# b = np.array([[1, 2, 3], [4, 5, 6]])  # 2 Boyutlu (Matrix)

# # 2. Özel Array'ler üretme
# zeros = np.zeros((2, 3))  # 2 satır, 3 sütunluk sıfırlardan oluşan matris
# ones = np.ones((3, 3))  # 3x3'lük 1'lerden oluşan matris
# full_val = np.full((2, 2), 7)  # Her elemanı 7 olan 2x2 matris
# identity = np.eye(3)  # 3x3'lük birim matris (köşegenler 1)

# # 3. Aralık ve Sayı Dizileri
# seq = np.arange(0, 10, 2)  # 0'dan 10'a kadar 2'şer artan: [0, 2, 4, 6, 8]
# lin = np.linspace(0, 1, 5)  # 0 ile 1 arasında eşit aralıklı 5 sayı üretir

# arr = np.array([[1, 2, 3], [4, 5, 6]])

# print(arr.ndim)  # Boyut sayısı (Örn: 2)
# print(arr.shape)  # Matrisin boyutu / şekli (Örn: (2, 3) -> 2 satır, 3 sütun)
# print(arr.size)  # Toplam eleman sayısı (Örn: 6)
# print(arr.dtype)  # Veri tipi (Örn: int64, float64)

# # Veri tipini değiştirme (Type casting)
# float_arr = arr.astype("float64")

# # Boyutlandırma (Reshape)
# reshaped = arr.reshape(3, 2)  # 2x3'lük matrisi 3x2 yapar (eleman sayısı tutmalı!)

# arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

# print(arr[0, 1])  # 0. satır, 1. sütun -> 20
# print(arr[:, 1])  # Tüm satırlar, sadece 1. sütun -> [20, 50, 80]
# print(arr[0:2, 0:2])  # İlk 2 satır ve ilk 2 sütunu kesip alır (Submatrix)

# arr = np.array([10, 25, 30, 45, 50])

# # 30'dan büyük olanları seç
# filtre = arr > 30
# print(arr[filtre])  # Çıktı: [45, 50]

# # Tek satırda yazımı:
# print(arr[arr > 30])

# arr = np.array([1, 4, 9, 16])

# print(np.sqrt(arr))  # Karekök alır: [1., 2., 3., 4.]
# print(np.exp(arr))  # Üstel fonksiyon
# print(np.sin(arr))  # Trigonometrik işlemler

# # İstatiksel Özetler
# data = np.array([10, 20, 30, 40])
# print(np.sum(data))  # Toplam: 100
# print(np.mean(data))  # Ortalama: 25.0
# print(np.min(data)), print(np.max(data))  # Min ve Max değerler
# print(np.std(data))  # Standart sapma

# a = np.array([[1, 2], [3, 4]])
# b = np.array([[5, 6], [7, 8]])

# # Yatay ve Dikey Birleştirme
# h_join = np.hstack((a, b))  # Yan yana ekler
# v_join = np.vstack((a, b))  # Alt alta ekler




# import numpy as np
# import pandas as pd

# # 1. Veri Okuma (CSV, Excel vb.)
# df = pd.read_csv("dosya_adi.csv")
# df_excel = pd.read_excel("dosya_adi.xlsx", sheet_name="Sayfa1")

# # 2. DataFrame Oluşturma (Sözlük yapısından)
# data = {
#     "Isim": ["Ali", "Ayşe", "Mehmet"],
#     "Yas": [22, 25, 29],
#     "Sehir": ["Ankara", "İstanbul", "İzmir"],
# }
# df = pd.DataFrame(data)

# # 3. Veriyi Dışa Aktarma (Kaydetme)
# df.to_csv("yeni_dosya.csv", index=False)  # Index'i kaydetmez
# df.to_excel("yeni_dosya.xlsx", index=False)

# df.head(5)  # İlk 5 satırı gösterir (varsayılan 5)
# df.tail(3)  # Son 3 satırı gösterir
# df.shape  # Boyut (Satır, Sütun)
# df.info()  # Sütun isimleri, veri tipleri ve boş (null) değer sayıları
# df.describe()  # Sayısal sütunların istatistiksel özeti (ortalama, min, max, std vb.)
# df.columns  # Sütun isimlerini liste olarak verir

# # Tek sütun seçme (Series döner)
# df["Isim"]

# # Birden fazla sütun seçme (DataFrame döner)
# df[["Isim", "Yas"]]

# # .loc[] -> Etiket (isim) bazlı seçim [satir_etiketi, sutun_adi]
# print(df.loc[0, "Isim"])  # 0. satırdaki 'Isim' değerini getirir
# print(df.loc[0:2, ["Isim", "Yas"]])  # 0 ile 2. satırlar arası, belirtilen sütunlar

# # .iloc[] -> Konum / indeks (sayısal sıra) bazlı seçim [satir_index, sutun_index]
# print(df.iloc[0, 0])  # 0. satır, 0. sütun
# print(df.iloc[0:2, 0:2])  # İlk 2 satır ve ilk 2 sütun

# # Yaşı 23'ten büyük olanları getir
# filtreli_df = df[df["Yas"] > 23]

# # Birden fazla koşul (VE: &, VEYA: |)
# gelismis_filtre = df[(df["Yas"] > 20) & (df["Sehir"] == "Ankara")]
# print(df[gelismis_filtre])

# # Boş değerleri bulma (True/False matrisi döner)
# df.isnull()
# df.isnull().sum()  # Hangi sütunda kaç tane boş var gösterir

# # Boş değerleri silme
# df.dropna()  # İçinde NaN olan tüm satırları uçurur
# df.dropna(axis=1)  # İçinde NaN olan tüm sütunları uçurur

# # Boş değerleri doldurma
# df.fillna(0)  # Boşlukları 0 ile doldur
# df["Yas"].fillna(df["Yas"].mean(), inplace=True)  # Yaş sütunundaki boşlukları yaş ortalamasıyla doldur

# # Yeni sütun ekleme
# df["Maas"] = [15000, 20000, 25000]

# # Sütun silme
# df.drop("Maas", axis=1, inplace=True)

# # Sütun adı değiştirme
# df.rename(columns={"Yas": "Age"}, inplace=True)

# # apply() fonksiyonu ile sütuna özel operasyon uygulama
# df["Yas_Bir_Fazla"] = df["Age"].apply(lambda x: x + 1)

# # Şehirlere göre ortalama yaş hesabı
# print(df.groupby("Sehir")["Yas"].mean())

# # Birden fazla istatistik aynı anda (min, max, ortalama)
# print(df.groupby("Sehir")["Yas"].agg(["min", "max", "mean"]))

# # Alt alta birleştirme (Satır ekleme)
# toplu_df = pd.concat([df1, df2], ignore_index=True)

# # Yan yana / Ortak sütuna göre birleştirme (SQL Join mantığı)
# birlesik_df = pd.merge(df_calisanlar, df_departmanlar, on="ID", how="inner")




# import matplotlib.pyplot as plt
# import numpy as np

# # Örnek Veri
# x = np.array([1, 2, 3, 4, 5])
# y = np.array([10, 20, 25, 30, 50])

# # Çizgi Grafik Çizdirme
# plt.plot(
#     x, y, color="blue", linestyle="--", marker="o", linewidth=2, label="Trend"
# )

# # Grafik Süslemeleri
# plt.title("Ana Başlık", fontsize=14)
# plt.xlabel("X Ekseni Etiketi")
# plt.ylabel("Y Ekseni Etiketi")
# plt.legend()  # Lejantı (açıklamayı) göster
# plt.grid(True)  # Izgara çizgilerini aç

# # Ekrana Bastırma
# plt.show()

# kategoriler = ["A", "B", "C", "D"]
# degerler = [23, 45, 56, 12]

# # Dikey Sütun Grafik
# plt.bar(kategoriler, degeri, color="green")

# # Yatay Çubuk Grafik için: plt.barh() kullanılır.

# plt.title("Kategorik Kıyaslama")
# plt.show()

# x = np.random.rand(50)
# y = np.random.rand(50)

# plt.scatter(x, y, color="red", alpha=0.5)  # alpha: şeffaflık
# plt.title("Scatter (Dağılım) Grafiği")
# plt.show()

# veriler = np.random.randn(1000)  # Normal dağılımlı 1000 rastgele sayı

# plt.hist(veriler, bins=30, color="purple", edgecolor="black")
# plt.title("Histogram Dağılımı")
# plt.show()

# # 1 satır, 2 sütunluk bir tablo oluştur ve 1. grafiğe geç
# plt.subplot(1, 2, 1)
# plt.plot(x, y, color="blue")
# plt.title("Grafik 1")

# # Aynı tabloda 2. grafiğe geç
# plt.subplot(1, 2, 2)
# plt.bar(kategoriler, degerler, color="orange")
# plt.title("Grafik 2")

# plt.tight_layout()  # Grafiklerin birbirine girmesini önler
# plt.show()




# import matplotlib.pyplot as plt
# import seaborn as sns

# # Dahili örnek bir veri seti yükleyelim
# df = sns.load_dataset("tips")

# # Grafik temasını ve arka planı ayarlama
# sns.set_theme(style="darkgrid")  # Seçenekler: darkgrid, whitegrid, dark, white, ticks

# # Sadece sayısal sütunlar arası korelasyon hesabı
# corr = df.select_dtypes(include=["number"]).corr()

# # Isı haritası çizdirme
# plt.figure(figsize=(8, 6))
# sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
# plt.title("Korelasyon Isı Haritası")
# plt.show()

# # Scatter plot (Kategori bazlı renklendirme ile)
# plt.figure(figsize=(8, 5))
# sns.scatterplot(
#     data=df, x="total_bill", y="tip", hue="sex", style="time", s=100
# )
# plt.title("Toplam Hesap ve Bahşiş Dağılımı")
# plt.show()

# plt.figure(figsize=(8, 5))
# # Histogram + Çizgi yoğunluk grafiği bir arada
# sns.histplot(data=df, x="total_bill", kde=True, color="purple")
# plt.title("Veri Dağılımı ve Yoğunluk Eğrisi")
# plt.show()

# # Sütun (Bar) Grafik
# plt.figure(figsize=(8, 5))
# sns.barplot(data=df, x="day", y="total_bill", ci=None, palette="Blues")
# plt.title("Günlere Göre Ortalama Toplam Hesap")
# plt.show()

# # Kutu (Box) Grafik - Aykırı değerleri görmek için mükemmeldir
# plt.figure(figsize=(8, 5))
# sns.boxplot(data=df, x="day", y="total_bill", hue="sex", palette="Set2")
# plt.title("Günlük Hesap Dağılımı (Boxplot)")
# plt.show()