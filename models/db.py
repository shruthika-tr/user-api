import psycopg2
import time
from config import DB_CONFIG

# DATABASE CONNECTION
def get_db_connection():
    retries = 5
    while retries > 0:
        try:
            conn = psycopg2.connect(**DB_CONFIG)
            return conn
        except Exception as e:
            print("Waiting for DB...", e)
            retries -= 1
            time.sleep(2)

    raise Exception("Database not available")