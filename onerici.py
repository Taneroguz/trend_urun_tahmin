import pandas as pd
from urun_eslestirme import urun_oner_anahtar_kelimeye_gore

veri = pd.read_csv("trends_verisi.csv", parse_dates=["date"], index_col="date")
veri = veri.drop(columns="isPartial")

ortalama = veri[-30:].mean().sort_values(ascending=False)

print("📦 Anahtar Kelime Temelli Ürün Önerileri:\n")
for kelime in ortalama.index:
    print(f"{kelime}: {urun_oner_anahtar_kelimeye_gore(kelime)}")
