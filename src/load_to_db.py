import pandas as pd
import sqlite3
import os

INPUT_FILE = "data/processed/cleaned_user_logs.csv"
DB_PATH = "database/user_analytics.db"
TABLE_NAME = "user_logs"


def load_cleaned_data():
    df = pd.read_csv(INPUT_FILE, parse_dates=["timestamp", "event_date"])
    print(f"Loaded {len(df)} cleaned records")
    return df


def store_to_sqlite(df):
    os.makedirs("database", exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql(TABLE_NAME, conn, if_exists="replace", index=False)

        cursor = conn.cursor()

        # Verify row count
        cursor.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}")
        count = cursor.fetchone()[0]
        print(f"Stored {count} records in table '{TABLE_NAME}'")

        if count != len(df):
            print("Warning: mismatch between inserted and source data")

        # Create indexes (performance)
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_id ON user_logs(user_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_event_date ON user_logs(event_date)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_platform ON user_logs(platform)")

        # Show schema
        cursor.execute(f"PRAGMA table_info({TABLE_NAME})")
        schema = cursor.fetchall()

        print("\nTable schema:")
        for _, name, dtype, *_ in schema:
            print(f"   {name:<20} {dtype}")

    print(f"\nDatabase saved at {DB_PATH}")


def main():
    df = load_cleaned_data()
    store_to_sqlite(df)


if __name__ == "__main__":
    main()