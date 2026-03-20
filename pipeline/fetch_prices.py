import yfinance as yf
import pandas as pd

def fetch_coffee_prices():
    coffee = yf.Ticker("KC=F")
    df = coffee.history(period="30d")

    df.reset_index(inplace=True)
    df.to_csv("data/coffee_prices.csv", index=False)

    print("Saved coffee prices")

if __name__ == "__main__":
    fetch_coffee_prices()