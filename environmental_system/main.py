import api as API
import data_management as DM

data = API.get_weather_data()
API.print_insights(data)
#print(DM.load_csv_data())
API.analyze_trends()
alerts = API.check_alerts()
if alerts:
    for alert in alerts:
        print(alert)