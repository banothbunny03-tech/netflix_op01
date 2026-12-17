from pathlib import Path
import sqlite3
import pandas as pd

DB = "data/netflix.db"
CSV = "data/cleaned_netflix.csv"

def build_database():
    if not Path(CSV).exists():
        raise FileNotFoundError("Run `python preprocess.py` first.")
    df = pd.read_csv(CSV)
    with sqlite3.connect(DB) as conn:
        df.to_sql("netflix_titles", conn, if_exists="replace", index=False)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_netflix_type ON netflix_titles(type)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_netflix_year ON netflix_titles(release_year)")
    print(f"SQLite database created: {DB}")

if __name__ == "__main__":
    build_database()
