import requests
import pandas as pd
import os
from google.cloud import bigquery
from datetime import datetime, UTC
from dotenv import load_dotenv

# -------- CONFIG --------

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

if not API_KEY:
    raise ValueError("Missing OPENWEATHER_API_KEY in environment variables")

CITIES = ["London", "Buenos Aires", "New York"]
TABLE_ID = "data-pipeline-493322.weather_data.raw_weather"

# -------- EXTRACT --------
def extract():
    data = []

    for city in CITIES:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        json_data = response.json()

        data.append({
            "city": city,
            "temperature": json_data["main"]["temp"],
            "humidity": json_data["main"]["humidity"],
            "timestamp": datetime.now(UTC).isoformat()
        })

    return pd.DataFrame(data)

# -------- LOAD --------
def load_to_bigquery(df):
    client = bigquery.Client()

    job = client.load_table_from_dataframe(df, TABLE_ID)
    job.result()  # espera a que termine

    print("Data Loaded into BigQuery")

# -------- MAIN --------
if __name__ == "__main__":
    df = extract()
    print(df.head())

    load_to_bigquery(df)