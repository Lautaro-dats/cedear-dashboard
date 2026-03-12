import yfinance as yf
import pandas as pd

tickers = ["AAPL.BA", "GOOGL.BA", "TSLA.BA", "MSFT.BA", "AMZN.BA"]

data = yf.download(tickers, period="6mo", interval="1d")["Close"]
data = data.reset_index().melt(id_vars="Date", var_name="Ticker", value_name="Precio_ARS")

data.to_csv("cedears_precios.csv", index=False)
print("✅ Archivo generado correctamente!")