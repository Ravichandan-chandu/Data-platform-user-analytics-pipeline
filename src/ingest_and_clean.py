import pandas as pd
import os

INPUT_FILE = "data/raw/raw_user_logs.csv"
OUTPUT_FILE = "data/processed/cleaned_user_logs.csv"


def load_data():
    try:
        df = pd.read_csv(INPUT_FILE)
        print(f"Loaded {len(df)} records")
        return df
    except FileNotFoundError:
        print("Raw data file not found. Run generate_logs.py first.")
        exit()


def validate_data(df, label=""):
    print(f"\n-- Validation: {label} --")
    print(f"Shape: {df.shape}")
    print(f"\nDtypes:\n{df.dtypes}")
    print(f"\nNulls:\n{df.isnull().sum()}")
    print(f"\nDuplicates: {df.duplicated(subset=['log_id']).sum()}")
    print(f"\nStatus distribution:\n{df['status'].value_counts()}")


def clean_data(df):
    df.columns = df.columns.str.lower().str.strip()
    df = df.drop_duplicates(subset=["log_id"])

    critical_cols = ["log_id", "timestamp", "user_id", "platform", "event_type", "status"]
    df = df.dropna(subset=critical_cols)

    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df["event_date"] = pd.to_datetime(df["event_date"], errors="coerce")
    df["duration_seconds"] = pd.to_numeric(df["duration_seconds"], errors="coerce")
    df = df[df["duration_seconds"].notna()]
    df["duration_seconds"] = df["duration_seconds"].astype(int)

    df["hour_of_day"] = df["timestamp"].dt.hour
    df["day_of_week"] = df["timestamp"].dt.day_name()
    df["month"] = df["timestamp"].dt.to_period("M").astype(str)
    df["is_error"] = df["status"].isin(["failed", "timeout"]).astype(int)

    return df


def print_metrics(df):
    print("\n-- Basic Metrics --")
    print(f"Unique users:     {df['user_id'].nunique()}")
    print(f"Unique sessions:  {df['session_id'].nunique()}")
    print(f"Unique platforms: {df['platform'].nunique()}")

    print("\nDaily active users (sample):")
    print(df.groupby("event_date")["user_id"].nunique().head())


def save_data(df):
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nSaved {len(df)} records to {OUTPUT_FILE}")


def main():
    df = load_data()
    validate_data(df, label="raw")
    df_clean = clean_data(df)
    validate_data(df_clean, label="cleaned")
    print_metrics(df_clean)
    save_data(df_clean)


if __name__ == "__main__":
    main()