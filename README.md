# 📊 Dashboard CEDEARs - Argentina

Dashboard de seguimiento de precios de CEDEARs en tiempo real,
construido con Python y Power BI.

## 🛠️ Tecnologías
- Python (yfinance, pandas)
- Power BI Desktop
- Git / GitHub

## 📁 Estructura del proyecto
- `cedear.py` — extrae precios históricos de los últimos 6 meses
- `ultimo_precio.py` — obtiene el último precio de cada CEDEAR
- `cedears_precios.csv` — datos históricos
- `cedears_ultimo_precio.csv` — último precio por ticker
- `cedears_dashboard.pbix` — dashboard Power BI

## 📈 CEDEARs incluidos
AAPL.BA | GOOGL.BA | MSFT.BA | AMZN.BA | TSLA.BA

## 🚀 Cómo ejecutar
1. Instalar dependencias: `pip install yfinance pandas`
2. Ejecutar extracción: `python cedear.py`
3. Ejecutar último precio: `python ultimo_precio.py`
4. Abrir `cedears_dashboard.pbix` en Power BI Desktop

## 👤 Autor
Lautaro Caravario — github.com/Lautaro-dats
