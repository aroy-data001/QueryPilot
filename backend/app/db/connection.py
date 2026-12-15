
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from app.core.config import settings

connection_url = URL.create(
    "mssql+pyodbc",
    query={
        "odbc_connect": (
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=localhost\\SQLEXPRESS;"
            "DATABASE=NorthWind;"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )
    },
)

engine = create_engine(
    connection_url,
    pool_pre_ping=True,
)
