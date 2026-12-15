from sqlalchemy import inspect
from app.db.connection import engine

def get_db_schema():
    inspector = inspect(engine)

    tables = inspector.get_table_names()

    schema = {}

    for table in tables:
        columns = inspector.get_columns(table)
        foreign_key = inspector.get_foreign_keys(table)
        schema[table] = {
            "Column": [
                {
                    "name": column["name"],
                    "type": str(column["type"])
                }
                for column in columns
            ],
            "foreign keys": [
                {
                    "contraint key": fk["constrained_columns"],
                    "referred_table": fk["referred_table"],
                    "referred_columns": fk["referred_columns"]
                }
                for fk in foreign_key
            ]
        }

    return schema
