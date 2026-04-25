import time
from logger import setup_logger
import logging
import full_cycle as FC


setup_logger()
logger = logging.getLogger(__name__)

def main():
    while True:
        logger.info("===STARTING A NEW RUN===")
        try:
            FC.run_cycle()
        except Exception as e:
            logger.error(f"Cycle crashed: {e}")
        time.sleep(300)

if __name__ == "__main__":
    main()
