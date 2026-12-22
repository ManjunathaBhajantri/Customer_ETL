import pyodbc
import logging

from config import(
    server,
    driver,
    actual_database,
    config_valid
)
def get_connection():

    if not config_valid:
        logging.error("Configuration Is Invalid.")
        return None

    connecting_string = (
        f"DRIVER={{{driver}}};"
        f"SERVER={server};"
        f"DATABASE={actual_database};"
        f"Trusted_Connection=yes;"
        f"Encrypt=yes;"
        f"TrustServerCertificate=yes;"
    )
    connection = None

    try:
        connection = pyodbc.connect(connecting_string)
        logging.info("Database Connected Successfully.")
        return connection
    except pyodbc.Error as error:
        logging.error(f"Database Connection Is Failed:{error}")
        return None
  

    