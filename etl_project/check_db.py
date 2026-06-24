import sqlite3
import pandas as pd

conn = sqlite3.connect("database/etl.db")

df = pd.read_sql(
    "SELECT * FROM student_data",
    conn
)

print(df)

conn.close()