from db_connection import get_connection
import logging

def extract_customers(last_watermark):

    connection = get_connection()

    if connection is None:
        logging.error("Extraction Database Connection Failed.")
        return None
    else:

        cursor = None
        try:
            cursor = connection.cursor()
            cursor.execute("""
               SELECT 
               customer_id,
               customer_name,
               city,
               sales_amount,
               modified_date
               FROM dbo.PythonCustomers
               WHERE modified_date > ? 
            """ , last_watermark)

            customer = cursor.fetchall()
            logging.info(f"Extracted {len(customer)} Customer records.")
            return customer
        except Exception as error:
            logging.error(f"Extracted Failed:{error}")
            return None
        finally:
            if cursor is not None:
                cursor.close()
            connection.close()
            logging.info("Extraction Resource closed.")