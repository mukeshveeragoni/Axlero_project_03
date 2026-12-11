
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
ML_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = ML_ROOT / "data" / "processed" / "supply_chain_cleaned.csv"
CHART_DIR = ML_ROOT / "eda" / "charts"


def analyze_data():

    # Load cleaned dataset
    df = pd.read_csv(DATA_FILE)

    CHART_DIR.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    print("SUPPLYPRESCRIPT - EXPLORATORY DATA ANALYSIS")
    print("=" * 50)

    # 1. Basic dataset information
    print("\nDataset Shape:", df.shape)
    print("\nDataset Information:")
    print(df.info())

    # 2. Shipment delay statistics
    print("\nDelay Statistics:")
    print(df["delay_days"].describe())

    # 3. Shipment status analysis
    df["delivery_status"] = df["delay_days"].apply(
        lambda x: "Delayed" if x > 0
        else "Early" if x < 0
        else "On Time"
    )

    print("\nDelivery Status Counts:")
    print(df["delivery_status"].value_counts())

    # Chart 1: Delivery status distribution
    plt.figure(figsize=(8, 5))
    sns.countplot(
        data=df,
        x="delivery_status",
        order=["Early", "On Time", "Delayed"]
    )
    plt.title("Shipment Delivery Status Distribution")
    plt.xlabel("Delivery Status")
    plt.ylabel("Number of Shipments")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "delivery_status.png")
    plt.close()

    # Chart 2: Delay distribution
    plt.figure(figsize=(9, 5))
    sns.histplot(df["delay_days"], bins=30, kde=True)
    plt.title("Shipment Delay Distribution")
    plt.xlabel("Delay Days (Negative = Early Delivery)")
    plt.ylabel("Number of Shipments")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "delay_distribution.png")
    plt.close()

    # 4. Shipping mode analysis
    shipping_analysis = df.groupby("shipping_mode").agg(
        total_shipments=("shipment_id", "count"),
        average_delay_days=("delay_days", "mean"),
        delayed_shipments=("is_delayed", "sum")
    ).reset_index()

    shipping_analysis["delayed_percentage"] = (
        shipping_analysis["delayed_shipments"]
        / shipping_analysis["total_shipments"] * 100
    )

    print("\nShipping Mode Analysis:")
    print(shipping_analysis)

    shipping_analysis.to_csv(
        ML_ROOT / "eda" / "shipping_mode_analysis.csv",
        index=False
    )

    # Chart 3: Average delay by shipping mode
    plt.figure(figsize=(9, 5))
    sns.barplot(
        data=shipping_analysis,
        x="shipping_mode",
        y="average_delay_days"
    )
    plt.title("Average Delay by Shipping Mode")
    plt.xlabel("Shipping Mode")
    plt.ylabel("Average Delay (Days)")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "average_delay_by_mode.png")
    plt.close()

    # Chart 4: Shipment count by shipping mode
    plt.figure(figsize=(9, 5))
    sns.countplot(data=df, x="shipping_mode")
    plt.title("Shipments by Shipping Mode")
    plt.xlabel("Shipping Mode")
    plt.ylabel("Number of Shipments")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "shipments_by_mode.png")
    plt.close()

    # 5. Order value analysis
    print("\nOrder Value Statistics:")
    print(df["order_value"].describe())

    # Chart 5: Order value distribution
    plt.figure(figsize=(9, 5))
    sns.histplot(df["order_value"], bins=30, kde=True)
    plt.title("Order Value Distribution")
    plt.xlabel("Order Value")
    plt.ylabel("Number of Shipments")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "order_value_distribution.png")
    plt.close()

    print("\nEDA completed successfully!")
    print("Charts saved in:", CHART_DIR)


if __name__ == "__main__":
    analyze_data()
