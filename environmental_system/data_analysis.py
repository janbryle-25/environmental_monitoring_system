import data_management as DM

weather = {

    # Clear
    "Clear": {
        "clear sky": 0
    },

    # Clouds (low risk, visual impact only)
    "Clouds": {
        "few clouds": 1,
        "scattered clouds": 1,
        "broken clouds": 2,
        "overcast clouds": 3
    },

    # Drizzle (light precipitation)
    "Drizzle": {
        "light intensity drizzle": 3,
        "drizzle": 4,
        "heavy intensity drizzle": 5,
        "light intensity drizzle rain": 4,
        "drizzle rain": 5,
        "heavy intensity drizzle rain": 6,
        "shower rain and drizzle": 6,
        "heavy shower rain and drizzle": 7,
        "shower drizzle": 4
    },

    # Rain (clear escalation above drizzle)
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

    # Thunderstorm (always higher than rain)
    "Thunderstorm": {
        "light thunderstorm": 6,
        "thunderstorm": 7,
        "thunderstorm with light rain": 7,
        "thunderstorm with rain": 8,
        "thunderstorm with heavy rain": 9,
        "heavy thunderstorm": 9,
        "ragged thunderstorm": 10,
        "thunderstorm with drizzle": 7,
        "thunderstorm with heavy drizzle": 9
    },

    # Snow (moderate to severe depending on intensity)
    "Snow": {
        "light snow": 4,
        "snow": 5,
        "light rain and snow": 5,
        "light shower snow": 6,
        "shower snow": 7,
        "heavy snow": 7,
        "rain and snow": 7,
        "heavy shower snow": 8,
        "shower sleet": 6,
        "light shower sleet": 5
    },

    # Atmosphere (visibility + environmental hazards)
    "Atmosphere": {
        "mist": 1,
        "smoke": 2,
        "haze": 2,
        "sand/dust whirls": 3,
        "fog": 3,
        "dust": 2,
        "sand": 3,
        "volcanic ash": 4,
        "squalls": 8,
        "tornado": 10
    }
}

def get_insights(data):
    if not data:
        return("No available data for insights")
    try:
        parsed = DM.parse_data(data)

        DM.store_data(parsed)

        return{
            "temperature" : parsed["temperature"],
            "humidity" : parsed["humidity"],
            "description" : parsed["description"],
            "main" : parsed["main"]
        }

    except (KeyError, TypeError) as e:
        print(f"Exception error: {e}")
    
def display_insights(insights):
    print("Current Conditions:")
    print(f"Temperature: {round(insights['temperature'])}°C")
    print(f"Humidity: {insights['humidity']}%")
    print(f"Weather: {insights['description']}")

def analyze_trends():
    data = DM.load_csv_data()
    if len(data) < 2:
        return print("Not enough data")
    
    latest = data[-1]
    prev = data[-2]

    print("Trend Analysis: ")

    latest_temp = float(latest["temperature"])
    prev_temp = float(prev["temperature"])

    analyze_temperature(latest_temp=latest_temp, 
                        prev_temp=prev_temp)

    latest_humidity = float(latest["humidity"])
    prev_humidity = float(prev["humidity"])

    analyze_humidity(latest_humidity=latest_humidity, 
                     prev_humidity=prev_humidity)


    latest_weather_description =  latest["weather_description"]
    prev_weather_description =  prev["weather_description"]
    latest_weather_type = latest["weather_type"]
    prev_weather_type = prev["weather_type"]
    latest_weather_val = int(weather[latest_weather_type][latest_weather_description])
    prev_weather_val = int(weather[prev_weather_type][prev_weather_description])

    analyze_weather_intensity(
        latest_weather_type=latest_weather_type, 
        prev_weather_type=prev_weather_type,
        latest_weather_description=latest_weather_description,
        prev_weather_description=prev_weather_description,
        latest_weather_val=latest_weather_val,
        prev_weather_val=prev_weather_val)
    
    analyze_weather_activity(latest_weather_val=latest_weather_val)
        

    latest_time_stamp = latest["time_stamp"] 

    print(f"Severity Index: {latest_weather_val}") 
    print(f"Historical Records: {len(data)} entries")
    print(f"Last Updated: {latest_time_stamp}")


def analyze_temperature(latest_temp, prev_temp):
    if latest_temp > prev_temp:
        print("Temperature change detected: increase📈")
    elif latest_temp < prev_temp:
        print("Temperature change detected: decrease📉")
    else:
        print("Temperature remains the same.")

def analyze_humidity(latest_humidity, prev_humidity):
    if latest_humidity > prev_humidity:
            print("Humidity change detected: increase📈")
    elif latest_humidity < prev_humidity:
        print("Humidity change detected: decrease📉")
    else:
        print("Humidity remains the same.")
        
def analyze_weather_intensity(latest_weather_type, prev_weather_type, 
                              latest_weather_description, 
                              prev_weather_description, 
                              latest_weather_val, 
                              prev_weather_val ):
    
    if(latest_weather_type == prev_weather_type):
        print(f"Previous Weather: {prev_weather_description}")
        print(f"Latest Weather: {latest_weather_description}")

        if(latest_weather_val > prev_weather_val):
            print(f"{latest_weather_type}:  intensity increased")
        elif(latest_weather_val < prev_weather_val):
            print(f"{latest_weather_type}: intensity decreased")
        else:
            print(f"{latest_weather_type}: intensity unchanged.")

    else:
        print(f"Weather state changed: {prev_weather_type} → {latest_weather_type}")
        print(f"Previous Weather: {prev_weather_description}")
        print(f"Latest Weather: {latest_weather_description}")

        if(latest_weather_val > prev_weather_val):
            print("Transition: higher intensity category.")
        elif(latest_weather_val < prev_weather_val):
            print("Transition: lower intensity category.")
        else:
            print("Transition: similar intensity level")

def analyze_weather_activity(latest_weather_val):
    if 0 <= latest_weather_val <= 2:
        print("Condition: Low activity")
    elif 3 <= latest_weather_val <= 5:
        print("Condition: Moderate activity")
    elif 6 <= latest_weather_val <= 7:
        print("Condition: High activity")
    else:
         print("Condition: Extreme activity")

def check_alerts():
    data = DM.load_csv_data()
    if not data:
        return("No available data for alerts")
    latest = data[-1]

    temp_latest = float(latest["temperature"])
    humid_latest = float(latest["humidity"])
    weather_type_latest = latest["weather_type"]
    weather_desc_latest = latest["weather_description"]
    weather_latest_val =  weather[weather_type_latest][weather_desc_latest] 

    alerts = []

    # 1. Weather severity first
    if 0 <= weather_latest_val <= 2:
        alerts.append("Normal weather conditions")
    elif 3 <= weather_latest_val <= 5:
        alerts.append("Moderate weather activity — monitor conditions")
    elif 6 <= weather_latest_val <= 7:
        alerts.append("High weather activity — caution advised")
    else:
        alerts.append("Extreme weather conditions — take precautions")

    # 2. Environmental factors (supporting signals)
    if temp_latest > 35:
        alerts.append("High temperature detected")

    if humid_latest > 80:
        alerts.append("High humidity detected")

    
    return alerts
    