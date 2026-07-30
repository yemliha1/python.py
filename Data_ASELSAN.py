import datetime as dt
import matplotlib.pyplot as plt
import yfinance as yf


ticker = "ASELS.IS"

# Download historical data
df = yf.download(
    ticker, start="2020-01-01", end=dt.datetime.now().strftime("%Y-%m-%d")
)

# Display the first few rows
print(df.head())

# Plot the closing prices
plt.figure(figsize=(15, 10))
plt.plot(df["Close"], label="Close Price", color="b")
plt.title(f"{ticker} Closing Price")
plt.xlabel("Date")
plt.ylabel("Price (TRY)")
plt.legend()
plt.grid(True)
plt.show()













