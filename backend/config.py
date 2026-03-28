import os
from dotenv import load_dotenv

load_dotenv()

DB_CONNECTION = (
    f"DRIVER={{ODBC Driver 18 for SQL Server}};"
    f"SERVER={os.getenv('DB_SERVER')};"
    f"DATABASE={os.getenv('DB_NAME')};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

SECRET = os.getenv("SECRET")