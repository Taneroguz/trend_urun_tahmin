import pandas as pd
import matplotlib.pyplot as plt


veri = pd.read_csv("trends_verisi.csv", parse_dates=["date"], index_col="date")


print("📄 İlk 5 satır:")
print(veri.head())

veri.drop(columns="isPartial").plot(figsize=(12, 6))
plt.title("Google Trends Zaman Serisi")
plt.xlabel("Tarih")
plt.ylabel("Arama Hacmi (0-100)")
plt.legend(title="Kelimeler")
plt.grid(True)
plt.tight_layout()
plt.show()
