import csv
import os
from datetime import datetime

CSV_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data_files")
os.makedirs(CSV_FOLDER, exist_ok=True)  # create folder if missing
CSV_FILE = os.path.join(CSV_FOLDER, "data.csv")

def append_row(temperature, humidity, weather_desc):
    file_exists = os.path.isfile(CSV_FILE)
    timestamp = datetime.now().isoformat()

    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow(["timestamp","temperature","humidity","weather_description"])
        
        writer.writerow([timestamp,temperature,humidity,weather_desc])
