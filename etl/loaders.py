import sqlite3
import pandas as pd

class SQLiteLoader:
    def __init__(self, db_path: str, table: str):
        self.db_path = db_path
        self.table = table

    def load(self, df: pd.DataFrame):
        conn = sqlite3.connect(self.db_path)
        try:
            df.to_sql(self.table, conn, if_exists="replace", index=False)
        finally:
            conn.close()
