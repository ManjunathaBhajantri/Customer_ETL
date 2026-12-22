import os 
import logging
from dotenv import load_dotenv
logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
)
load_dotenv()

environment = os.getenv("ETL_ENV")
server = os.getenv("DB_SERVER")
driver = os.getenv("DB_DRIVER")
environment_database = None
config_valid = False
actual_database = os.getenv("DB_NAME")
required_config = [environment,server,driver,actual_database]

if any(not value or not value.strip() for value in required_config):
    logging.error("Missing Configuration.")
else:
    if environment == "DEVELOPMENT":
        logging.info(f"Current Envirionment:{environment}")
        environment_database = "DE_Development"
    elif environment == "TESTING" :
        logging.info(f"Current Envirionment:{environment}")
        environment_database = "DE_Testing"
    elif environment == "PRODUCTION":
        logging.info(f"Current Envirionment:{environment}")
        environment_database = "DE_Production"
    else:
        logging.error("Environment variable not found")
    
    if environment_database is None:
        logging.info("Environment Databse selected Failed.")
    else:
        config_valid = True
        logging.info(f"Selected Databse:{environment_database}")
        logging.info(f"Server:{server}")
        logging.info(f"Actual_Database:{actual_database}")
        logging.info("All Congiguration Are Valid.")