# Ürün kategorilerini anahtar kelimelere göre eşleştiriyoruz

def urun_kategorileri():
    return {
        "spor": ["yoga", "fitness", "koşu", "pilates", "protein", "spor salonu"],
        "kozmetik": ["güneş", "spf", "bakım", "krem", "nemlendirici"],
        "eğitim": ["pazarlama", "kurs", "kitap", "öğren", "eğitim"],
        "çocuk": ["oyuncak", "bebek", "zeka", "çocuk", "eğitici"],
        "teknoloji": ["robot", "ai", "yapay zeka", "teknoloji", "cihaz"]
    }

def urun_oner_anahtar_kelimeye_gore(kelime):
    kelime = kelime.lower()
    kategoriler = urun_kategorileri()

    for kategori, anahtarlar in kategoriler.items():
        for anahtar in anahtarlar:
            if anahtar in kelime:
                return f"{kategori.capitalize()} ürünleri önerilir."

    return "Genel ürünler önerilir (kategori eşleşmedi)."
