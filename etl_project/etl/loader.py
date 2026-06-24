import sqlite3
import os

from etl.logger import logger

def load(df):

    try:

        logger.info("Loading Started")

        os.makedirs("database", exist_ok=True)

        db_path = "database/etl.db"

        conn = sqlite3.connect(db_path)

        df.to_sql(
            "student_data",
            conn,
            if_exists="replace",
            index=False
        )

        conn.close()

        print("\n✅ Data Loaded Into SQLite Successfully")
        print(f"Database Location : {db_path}")

        logger.info("Loading Completed Successfully")

    except Exception as e:

        logger.error(f"Loading Failed : {e}")

        print(f"\n❌ Loading Error: {e}")