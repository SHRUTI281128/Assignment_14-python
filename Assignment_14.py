import logging

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)

# Demonstrate different logging levels
logging.debug("This is a DEBUG message")
logging.info("This is an INFO message")
logging.warning("This is a WARNING message")
logging.error("This is an ERROR message")
logging.critical("This is a CRITICAL message")



'''OUTPUT 

2026-11-26 11:54:58,014 - DEBUG - This is a DEBUG message
2026-11-26 11:54:58,015 - INFO - This is an INFO message
2026-11-26 11:54:58,015 - WARNING - This is a WARNING message
2026-11-26 11:54:58,015 - ERROR - This is an ERROR message
2026-11-26 11:54:58,015 - CRITICAL - This is a CRITICAL message'''