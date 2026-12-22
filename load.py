from db_connection import get_connection
import logging

def load_customers(valid_customers):


    if not valid_customers:
        logging.error("Loading Valid Customers Is Failed.")
        return None
    else:
        connection = get_connection()
        if connection is None:
            logging.error("Database Connection Failed.")
            return None
        cursor = None
        existing_ids = set()
        records_to_update = []
        records_to_insert = []
        update_rows = []
        insert_rows = []
        try: 
            load_rows =[
                        (
                        customers["customer_id"],
                        customers["customer_name"],
                        customers["city"],
                        customers["sales_amount"]
                        )
                        for customers in valid_customers
                    ]
            cursor = connection.cursor()
            cursor.execute("""select customer_id from load_customers""")
            rows = cursor.fetchall()
            for row in rows:
                existing_ids.add(row[0])
            for record in load_rows:
                if record[0] in existing_ids:
                    records_to_update.append(record)
                else:
                    records_to_insert.append(record)
                    existing_ids.add(record[0])
            for record in records_to_update:
                update_row = (
                    record[1], #customer_name
                    record[2], #city
                    record[3], #sales_amount
                    record[0]  # Customer_id
                )
                update_rows.append(update_row)
            for record in records_to_insert:
                insert_rows.append(record)
           
            if update_rows:
                    cursor.fast_executemany = True
                    cursor.executemany("""
                    UPDATE load_customers
                    SET
                        customer_name = ?,
                        city = ?,
                        sales_amount = ?
                    WHERE customer_id = ?
                    """,update_rows)
            if insert_rows:
                    cursor.fast_executemany = True
                    cursor.executemany("""INSERT INTO load_customers(customer_id,customer_name,city,sales_amount) 
                    values(?,?,?,?)""",insert_rows)
            insert_count = len(insert_rows)
            update_count = len(update_rows)
            connection.commit()
            logging.info("Loaded Customer Record Successully...")
            logging.info(f"Inserted Customers :{insert_count}.")
            logging.info(f"Updated Customer:{update_count}. ")
            return insert_count,update_count
        except Exception as error:
            if connection is not None:
                try:
                    connection.rollback()
                except Exception as roll_back_error:
                    logging.error(f"Rollback is Failed:{roll_back_error}")
                logging.error(f"Loadign Processed Failed:{error}")
        finally:
            if cursor is not None:
                cursor.close()
            connection.close()
