import requests
import data_management as DM
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

weather = {
    # Clear
    "Clear": {
        "clear sky": 0
    },

    # Clouds
    "Clouds": {
        "few clouds": 1,
        "scattered clouds": 2,
        "broken clouds": 3,
        "overcast clouds": 4
    },

    # Drizzle
    "Drizzle": {
        "light intensity drizzle": 3,
        "drizzle": 4,
        "heavy intensity drizzle": 5,
        "light intensity drizzle rain": 4,
        "drizzle rain": 5,
        "heavy intensity drizzle rain": 6,
        "shower rain and drizzle": 6,
        "heavy shower rain and drizzle": 7,
        "shower drizzle": 5
    },

    # Rain
    "Rain": {
        "light rain": 4,
        "moderate rain": 5,
        "heavy intensity rain": 6,
        "very heavy rain": 7,
        "extreme rain": 8,
        "freezing rain": 8,
        "light intensity shower rain": 5,
        "shower rain": 6,
        "heavy intensity shower rain": 7,
        "ragged shower rain": 8
    },

    # Thunderstorm
    "Thunderstorm": {
        "thunderstorm with light rain": 6,
        "thunderstorm with rain": 7,
        "thunderstorm with heavy rain": 8,
        "light thunderstorm": 6,
        "thunderstorm": 7,
        "heavy thunderstorm": 8,
        "ragged thunderstorm": 9,
        "thunderstorm with light drizzle": 6,
        "thunderstorm with drizzle": 7,
        "thunderstorm with heavy drizzle": 8
    },

    # Snow / Sleet
    "Snow": {
        "light snow": 5,
        "snow": 6,
        "heavy snow": 7,
        "light shower sleet": 5,
        "shower sleet": 6,
        "light rain and snow": 6,
        "rain and snow": 7,
        "light shower snow": 6,
        "shower snow": 7,
        "heavy shower snow": 8
    },

    # Atmosphere
    "Atmosphere": {
        "mist": 1,
        "smoke": 1,
        "haze": 2,
        "sand/ dust whirls": 2,
        "fog": 3,
        "sand": 2,
        "dust": 2,
        "volcanic ash": 3,
        "squalls": 8,
        "tornado": 10
    }
}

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
        

        if "clouds" in weather_desc.lower():
            weather_type = "Cloudy"
        elif "clear" in weather_desc.lower():
            weather_type = "Clear"
        elif "thunderstorm" in weather_desc.lower():
            weather_type = "Thunderstorm"
        elif "snow" in weather_type.lower() or "sleet" in weather_desc.lower():   
            weather_type = "Snow"         
        elif "drizzle" in weather_type.lower():
            weather_type = "Drizzle"
        elif "rain" in weather_desc.lower():
            weather_type = "Rain"
        else:
            weather_type = "Atmosphere"

        DM.append_row(temperature,humidity,weather_desc, weather_type)

        print("Current Conditions: ")
        print(f"Temperature Today: {round(temperature)}°C")
        print(f"Humidity Today: {humidity}%")
        print(f"Weather Description: {weather_desc}")

    except (KeyError, TypeError) as e:
        print(f"Exception error: {e}")
    




def analyze_trends():
    data = DM.load_csv_data()
    if len(data) < 2:
        return print("Not enough data")
    
    latest = data[-1]
    prev = data[-2]

    print(latest)
    print(prev)

    temp_latest = float(latest["temperature"])
    temp_prev = float(prev["temperature"])

    humid_latest = float(latest["humidity"])
    humid_prev = float(prev["humidity"])

    weather_desc_latest =  latest["weather_description"]
    weather_desc_prev =  prev["weather_description"]

    weather_type_latest = latest["weather_type"]
    weather_type_prev = prev["weather_type"]

    print("Trend Analysis: ")
    if temp_latest > temp_prev:
        print("Temperature is Rising📈")
    elif temp_latest < temp_prev:
        print("Temperature is Dropping📉")
    else:
        print("Temperature is the same.")

    if humid_latest > humid_prev:
        print("Humidity is Rising📈")
    elif humid_latest < humid_prev:
        print("Humidity is Dropping📉")
    else:
        print("Humidity is the same.")
    
    weather_latest_val = float(weather[weather_type_latest][weather_desc_latest])
    weather_prev_val = float(weather[weather_type_prev][weather_desc_prev])

    if(weather_type_latest == weather_type_prev):
        if(weather_latest_val > weather_prev_val):
            print(f"{weather_type_latest} is rising.")
            print(f"Latest Weather: {weather_desc_latest}")
            print(f"Previous Weather: {weather_desc_prev}")
        elif(weather_latest_val < weather_prev_val):
            print(f"{weather_type_latest} is decreasing.")
            print(f"Latest Weather: {weather_desc_latest}")
            print(f"Previous Weather: {weather_desc_prev}")
        else:
            print("Weather is the same.")
            print(f"Latest Weather: {weather_desc_latest}")
            print(f"Previous Weather: {weather_desc_prev}")
    else:
        print("sdsd.")


    





def check_alerts():
    data = DM.load_csv_data()
    if not data:
        return("No available data for alerts")
    latest = data[-1]

    temp_latest = float(latest["temperature"])
    humid_latest = float(latest["humidity"])
    alerts = []

    if temp_latest > 35:
        alerts.append("High temperature detected.")
    if humid_latest > 80:
        alerts.append("High humidity detected.")
    
    return alerts
    