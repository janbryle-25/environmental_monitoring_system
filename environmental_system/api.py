import requests
import data_management as DM
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Access the API key
API_KEY = os.getenv("API_KEY")
lat = 14.79
lon = 120.88

url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric'

def get_weather_data():
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.RequestException as e:
        print(f"Request failed: {e}")




