import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
import datetime as dt

ticker = "TUPRS.IS"
df = yf.download(ticker, start="2020-01-01", end=dt.datetime.now().strftime("%Y-%m-%d") )
print(df.head())
plt.figure(figsize=(15, 10))
plt.plot(df["Close"], label="close price")
plt.title(f"{ticker} closing price")
plt.xlabel("date")
plt.ylabel("price")
plt.legend()
plt.show()
