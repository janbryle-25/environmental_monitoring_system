import csv
import os
from datetime import datetime
import logging

CSV_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data_files")
os.makedirs(CSV_FOLDER, exist_ok=True)  # create folder if missing
CSV_FILE = os.path.join(CSV_FOLDER, "data.csv")

logger = logging.getLogger(__name__)

def append_row(temperature, humidity, weather_desc, weather_type):
    file_exists = os.path.isfile(CSV_FILE)
    timestamp = datetime.now().isoformat()

    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["timestamp","temperature","humidity","weather_description","weather_type"])
        
        writer.writerow([timestamp,temperature,humidity,weather_desc,weather_type])
        logger.info("Data is stored in the database.")


def load_csv_data():
    with open(CSV_FILE, "r", newline="") as data:
        reader = csv.DictReader(data)
        return [row for row in reader]  # returns a list of dicts
    
def parse_data(data):
    return{
        "temperature" : data["main"]["temp"],
        "humidity" : data["main"]["humidity"],
        "description" : data["weather"][0]["description"],
        "main" : data["weather"][0]["main"]
    }

def store_data(parsed_data):
    append_row(
        parsed_data["temperature"],
        parsed_data["humidity"],
        parsed_data["description"],
        parsed_data["main"]
    )
    

