import api as API
import data_analysis as DA
import data_management as DM
from logger import setup_logger
import logging

logger = logging.getLogger(__name__)

def run_cycle():
    logger.info("=====RUN START=====")

    data = API.get_weather_data()

    insights = DA.get_insights(data)
    DA.display_insights(insights)

    DA.analyze_trends()

    alerts = DA.check_alerts()
    if alerts:
        for alert in alerts:
            print(alert)

    logger.info("=====RUN END=====")

