from db_connection import get_connection
import logging

def get_last_watermark():

    connection = get_connection()

    if connection is None:
        logging.error("Watermark Database Connection Failed.")
        return None

    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute("""SELECT last_watermark 
        FROM dbo.ETL_Watermark
        WHERE pipeline_name = ?;""","Customer_ETL")

        row = cursor.fetchone()

        if row is None:
            logging.error("Watermark not found.")
            return None
        return row[0]
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()


def update_watermark(new_watermark):

    connection = get_connection()

    if connection is None:
        logging.error("Watermark Database Connection Failed.")
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("""UPDATE dbo.ETL_Watermark
        SET
            last_watermark = ?,
            updated_at = SYSDATETIME()
        WHERE pipeline_name = ?;""",(new_watermark,"Customer_ETL"))
        update_rows = cursor.rowcount  
        if update_rows != 1:
                    logging.error("Watermark update failed: record not found.")
                    connection.rollback()
                    return False 
        else:   
            connection.commit()
            return True

    except Exception as error:
        if connection is not None:
            try:
                connection.rollback()
            except Exception as rollback_error:
                logging.error(f"Rollback Failed:{rollback_error}")
        logging.error(f"New Watermark Is failed:{error}")

        return False

    finally:
        if cursor is not None:
            cursor.close()
        connection.close()