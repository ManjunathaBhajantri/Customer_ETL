from extract import extract_customers
from transform import transform_customers
from watermark import get_last_watermark 
from watermark import update_watermark
from quarantine import save_rejected_customers
from load import load_customers
import logging

import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/etl.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

def run_pipeline():
    last_watermark = get_last_watermark()
    logging.info(f"Last Watermark:{last_watermark}")

    if last_watermark is None:
        logging.error("last_watermark has a Invalid Watermark..")
    
    else:
        customers = extract_customers(last_watermark)

        if customers is None:
            logging.error("Extraction Failed. pipeline stopped.")
            return None
        logging.info(f"extracted {len(customers)} customers.")
        
        if not customers:
           logging.info("No new or modified customers found.")
           return

        transform_result = transform_customers(customers)

        if transform_result is None:
            logging.error("Transforming Failed.. PipeLine Stopped...")
            return None
        valid_customers,rejected_customers = transform_result
        logging.info(f"Valid Customer:{len(valid_customers)}")
        logging.info(f"Rejected Customer:{len(rejected_customers)}")

        load_success = True
        inserted_count = 0
        updated_count = 0
        if valid_customers:
            load_result = load_customers(valid_customers)
            if load_result is None:
                load_success = False
                logging.error("Customer Loading Failed.")
            else:
                inserted_count,updated_count = load_result
                logging.info(f"Successfully Loaded.. Inserted:{inserted_count} | Updated:{updated_count}")
        else:
                    logging.error("NO Valid Customer Available for Loading..")
        quarantine_success = save_rejected_customers(rejected_customers)

        if load_success and quarantine_success:
                new_watermark = max(
                                        customer[4]
                                        for customer in customers
                                     )
                watermark_result =  update_watermark(new_watermark)
                if watermark_result:
                       logging.info(f"Updated New Watermark Successfully...{watermark_result}")
                else:   
                       logging.error("Failed To Updated New Watermark.")
        else:
                logging.error("Failed To Loading Quaratine..... Watermar Not Found...")
        

        logging.info("ETL PipeLine Excuted Completed..")
        

if __name__ == "__main__":
    run_pipeline()
