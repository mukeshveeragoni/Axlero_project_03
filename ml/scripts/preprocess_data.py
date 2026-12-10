
import pandas as pd
from pathlib import Path

# Define dataset paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_FILE = PROJECT_ROOT / "data" / "raw" / "supply_chain_dataset.csv"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_FILE = PROCESSED_DIR / "supply_chain_cleaned.csv"


def preprocess_data():
    # Load original dataset
    df = pd.read_csv(RAW_FILE)

    print("Original dataset shape:", df.shape)

    # Remove duplicate records
    df = df.drop_duplicates()

    # Convert date column
    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="coerce"
    )

    # Convert numeric columns
    numeric_columns = [
        "actual_shipping_days",
        "scheduled_shipping_days",
        "quantity",
        "order_value",
        "delay_days",
        "is_delayed"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Remove records with invalid required values
    required_columns = [
        "shipment_id",
        "order_id",
        "origin",
        "destination",
        "shipping_mode",
        "order_date",
        "actual_shipping_days",
        "scheduled_shipping_days",
        "quantity",
        "order_value"
    ]

    df = df.dropna(subset=required_columns)

    # Recalculate delay targets
    df["delay_days"] = (
        df["actual_shipping_days"]
        - df["scheduled_shipping_days"]
    )

    df["is_delayed"] = (df["delay_days"] > 0).astype(int)

    # Create processed data directory
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    # Save cleaned dataset
    df.to_csv(OUTPUT_FILE, index=False)

    print("\nPreprocessing completed!")
    print("Cleaned dataset shape:", df.shape)
    print("Missing values remaining:", df.isnull().sum().sum())
    print("Duplicate rows remaining:", df.duplicated().sum())
    print("Saved file:", OUTPUT_FILE)


if __name__ == "__main__":
    preprocess_data()
