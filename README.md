# Coffee Market Intelligence System ☕

This project builds a data pipeline and dashboard to analyze global coffee markets.

## Features
- Coffee futures price tracking (KC=F)
- Brazil weather monitoring (Minas Gerais)
- Time-series data pipeline
- Interactive dashboard (Streamlit)

## Tech Stack
- Python
- Pandas
- Streamlit
- APIs (Yahoo Finance, OpenWeather)

## Run

```bash
python pipeline/fetch_prices.py
python pipeline/fetch_weather.py
streamlit run dashboard/app.py