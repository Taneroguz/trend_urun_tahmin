from pytrends.request import TrendReq
import pandas as pd


pytrends = TrendReq(hl='tr-TR', tz=180)


kelimeler = ["yoga", "dijital pazarlama", "protein tozu", "güneş kremi", "oyuncak"]


pytrends.build_payload(kelimeler, cat=0, timeframe='today 12-m', geo='TR', gprop='')


veri = pytrends.interest_over_time()


veri.to_csv("trends_verisi.csv")

print("✅ Veriler başarıyla çekildi ve trends_verisi.csv dosyasına kaydedildi.")

