
import os
import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    "host": "localhost",
    "database": "supplyprescript",
    "user": "postgres",
    "password": os.getenv("DB_PASSWORD"),
    "port": 5432
}


def get_db_connection():
    password = DB_CONFIG["password"]

    if not password:
        raise RuntimeError("DB_PASSWORD environment variable is not set")

    return psycopg2.connect(**DB_CONFIG)
