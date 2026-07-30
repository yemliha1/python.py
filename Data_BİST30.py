import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf


bist30_hisseler=[
    "AKBNK.IS",
    "ALARK.IS",
    "ASELS.IS",
    "ASTOR.IS",
    "BIMAS.IS",
    "BRSAN.IS",
    "DOAS.IS",
    "EREGL.IS",
    "FROTO.IS",
    "GARAN.IS",
    "GESAN.IS",
    "GUBRF.IS",
    "HALK.IS",
    "HEKTS.IS",
    "ISCTR.IS",
    "KCHOL.IS",
    "KONTR.IS",
    "KRDMD.IS",
    "ODAS.IS",
    "PETKM.IS",
    "PGSUS.IS",
    "SACHOL.IS",
    "SASA.IS",
    "SISEK.IS",
    "TAVHL.IS",
    "TCELL.IS",
    "THYAO.IS",
    "TUPRS.IS",
    "TOASO.IS",
    "YKBNK.IS",
   ]

plt.figure(figsize=(20,10))

for ticker in bist30_hisseler: 
    ticker =ticker.strip()
    df = yf.download(ticker, start="2024-01-01", end="2024-12-31")
    if not df.empty and "Close" in df.columns:
        fiyat = df["Close"]
        if isinstance(fiyat, pd.DataFrame):
            fiyatlar = fiyat.iloc[:,0]
            plt.plot(df.index, fiyatlar, label=ticker)

        plt.title("Bist30 Fiyat Grafiği")
        plt.xlabel("Tarih")
        plt.ylabel("Fiyat(TRY)")
        plt.legend(loc="upper left")
        plt.grid(True)
        plt.show()

