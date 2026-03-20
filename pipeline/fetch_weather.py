import requests
import pandas as pd
from datetime import datetime

API_KEY = "0ef29977f40b44d5f3603e3a815941a2"

def fetch_weather():
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": "Minas Gerais,BR",
        "appid": API_KEY
    }

    res = requests.get(url, params=params).json()

    # Check if the API response is valid
    if "main" not in res:
        print(f"Error: Invalid API response. {res.get('message', 'Unknown error')}")
        return

    data = {
        "time": datetime.now(),
        "temp": res["main"]["temp"],
        "humidity": res["main"]["humidity"]
    }

    df = pd.DataFrame([data])
    df.to_csv("data/weather.csv", mode="a", header=False, index=False)

    print("Saved weather data")

if __name__ == "__main__":
    fetch_weather()