import requests
import data_writer as DW
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Access the API key
API_KEY = os.getenv("API_KEY")
lat = 7.06
lon = 125.61

url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric'

def get_weather_data():
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        print(data)
        return data
    except requests.RequestException as e:
        print(f"Requestg failed: {e}")


def print_insights(data):
    if not data:
        return("No available data for insights")
    try:
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather_desc = data["weather"][0]["description"]

        DW.append_row(temperature,humidity,weather_desc)

        print(f"Temperature Today: {round(temperature)}°C")
        print(f"Humidity Today: {humidity}%")
        print(f"Weather Description: {weather_desc}")

    except (KeyError, TypeError) as e:
        print(f"Exception error: {e}")
    


