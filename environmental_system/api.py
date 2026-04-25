import requests
import os
from dotenv import load_dotenv
import logging 
import time

# Load .env file
load_dotenv()
logger = logging.getLogger(__name__)

# Access the API key
API_KEY = os.getenv("API_KEY")
lat = 14.79
lon = 120.88

url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric'

def get_weather_data(retries=3, delay=20):
    for attempt in range(retries):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            logger.info("Weather data fetched successfully.")
            return data
        except requests.RequestException as e:
            logger.warning(f"Attempt {attempt+1} failed: {e}")
            print(f"Request failed: {e}")
            time.sleep(delay)
    
    raise Exception("API failed after retries.")




