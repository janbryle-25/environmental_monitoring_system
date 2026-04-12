import api as API
import data_analysis as DA
import data_management as DM

data = API.get_weather_data()
insights = DA.get_insights(data)
DA.display_insights(insights)
#print(DM.load_csv_data())
DA.analyze_trends()
alerts = DA.check_alerts()
if alerts:
    for alert in alerts:
        print(alert)