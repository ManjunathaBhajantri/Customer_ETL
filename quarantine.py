from db_connection import get_connection
import logging
def save_rejected_customers(rejected_customers):
    
    quarantine_rows = []

    if not rejected_customers:
        logging.error("NO Rejected Customer Available.")
        return True
    for records in rejected_customers:
        customer_id,customer_name,city,sales_amount,modified_date = records["records"]
        reason = ";".join(records["reason"])
        customers = customer_id,customer_name,city,sales_amount,modified_date,reason
        quarantine_rows.append(customers)

    connection = get_connection()
    if connection is None:
        logging.error("Database Connection Is Failed.")
        return False
    
    cursor = None
    existing_ids = set()
    new_quarantine_rows = []
    inserted_count = 0
    skipped_count = 0
    try:
        cursor = connection.cursor()
        cursor.execute("""select customer_id,modified_date from dbo.RejectedCustomers""")
        rows = cursor.fetchall()

        for row in rows:
            existing_ids.add((row[0],row[1]))
        for record in quarantine_rows:
            key = (record[0] , record[4])
            if key not in existing_ids:
                new_quarantine_rows.append(record)
                existing_ids.add(key)
                inserted_count += 1
            else:
                skipped_count += 1
        if new_quarantine_rows:
            cursor.fast_executemany = True
            cursor.executemany("""
            INSERT INTO dbo.RejectedCustomers(
                customer_id,
                customer_name,
                city,
                sales_amount,
                modified_date,
                rejection_reason
            )
            values (?,?,?,?,?,?)
            """, new_quarantine_rows)
            connection.commit()
            logging.info(f"Rejected Customers {len(new_quarantine_rows)} Records.")
           
        else:
            logging.info(f"Rejected CUstomers Inserted:{inserted_count}.")
            logging.info(f"Rejected Customers Skipped:{skipped_count}.")
        return True
    except Exception as error:
        if connection is not None:
            try:
                connection.rollback()
                logging.error("Quarantine Trasanction Rolled Back..")
            except Exception as rollback_error:
                logging.error(f"Failed TO RollBack:{rollback_error}")
            logging.error(f"Rejected Customers Failed:{error}.")
            return False
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()

    

