import logging
import sys

def setup_logger():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return
    
    file_handler = logging.FileHandler("system.log")
    file_handler.setLevel(logging.INFO)

    # console_handler = logging.StreamHandler()
    # console_handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        '[%(asctime)s][%(levelname)s][%(name)s] - %(message)s'
    )

    file_handler.setFormatter(formatter)
    # console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    # logger.addHandler(console_handler)