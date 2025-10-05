import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Örnek ürün kategorileri
kategoriler = {
    "Spor": ["yoga", "fitness", "pilates", "protein", "koşu"],
    "Kozmetik": ["güneş", "spf", "bakım", "krem", "nemlendirici"],
    "Eğitim": ["pazarlama", "kurs", "kitap", "öğrenme", "eğitim"],
    "Çocuk": ["oyuncak", "bebek", "zeka", "çocuk", "eğitici"]
}

# Trend verilerini oku
veri = pd.read_csv("trends_verisi.csv", parse_dates=["date"], index_col="date")
veri = veri.drop(columns="isPartial")

# Son 30 gün ortalaması
ortalama = veri[-30:].mean().sort_values(ascending=False)
trend_kelimeler = ortalama.index.tolist()

# TF-IDF ile kelime vektörü oluştur
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(trend_kelimeler)
feature_names = vectorizer.get_feature_names_out()

print("📦 TF-IDF ile Önemli Kelimeler ve Kategoriler:\n")

for kelime in trend_kelimeler:
    kelime_lower = kelime.lower()
    kategori_bulundu = False
    for kategori, anahtarlar in kategoriler.items():
        for anahtar in anahtarlar:
            if anahtar in kelime_lower:
                print(f"{kelime}: {kategori} ürünleri önerilir")
                kategori_bulundu = True
                break
        if kategori_bulundu:
            break
    if not kategori_bulundu:
        print(f"{kelime}: Genel ürünler önerilir")
