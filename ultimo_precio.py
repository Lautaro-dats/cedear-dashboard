import pandas as pd

df = pd.read_csv("cedears_precios.csv")
df["Date"] = pd.to_datetime(df["Date"])
ultimo = df.sort_values("Date").groupby("Ticker").last().reset_index()
ultimo["Precio_ARS"] = ultimo["Precio_ARS"].round(0).astype(int)
ultimo.to_csv("cedears_ultimo_precio.csv", index=False)
print(ultimo)