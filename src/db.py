import os 
import psycopg
from dotenv import load_dotenv

def connect():
    load_dotenv()
    return psycopg.connect(
        host=os.environ.get("POSTGRES_HOST","localhost"),
        port=os.environ["POSTGRES_PORT"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        dbname=os.environ["POSTGRES_DB"],
    )
