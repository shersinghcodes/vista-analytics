import MySQLdb
import os

from dotenv import load_dotenv

load_dotenv()

def get_db_connection():

    try:

        connection = MySQLdb.connect(

            host=os.getenv("DB_HOST"),

            user=os.getenv("DB_USER"),

            passwd=os.getenv("DB_PASSWORD"),

            database=os.getenv("DB_NAME"),

            port=int(os.getenv("DB_PORT"))

        )

        return connection

    except Exception as e:

        print(f"Database Connection Error: {e}")

        return None