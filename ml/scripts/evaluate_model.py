
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# Project paths
ML_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = ML_ROOT / "data" / "processed" / "supply_chain_cleaned.csv"
MODEL_FILE = ML_ROOT / "models" / "shipment_delay_model.pkl"


def evaluate_model():

    print("SUPPLYPRESCRIPT - MODEL EVALUATION")
    print("=" * 50)

    # Load dataset and trained model
    df = pd.read_csv(DATA_FILE)
    model = joblib.load(MODEL_FILE)

    # Prepare date features
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["order_month"] = df["order_date"].dt.month
    df["order_day_of_week"] = df["order_date"].dt.dayofweek

    # Select the same features used during training
    features = [
        "origin",
        "destination",
        "shipping_mode",
        "scheduled_shipping_days",
        "quantity",
        "order_value",
        "order_month",
        "order_day_of_week"
    ]

    X = df[features]
    y = df["is_delayed"]

    # Recreate the same testing split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Predict using saved model
    y_pred = model.predict(X_test)

    # Calculate evaluation metrics
    print("\nEVALUATION METRICS")
    print("-" * 40)

    print(f"Accuracy:  {accuracy_score(y_test, y_pred) * 100:.2f}%")
    print(f"Precision: {precision_score(y_test, y_pred):.4f}")
    print(f"Recall:    {recall_score(y_test, y_pred):.4f}")
    print(f"F1 Score:  {f1_score(y_test, y_pred):.4f}")

    print("\nCLASSIFICATION REPORT")
    print(classification_report(y_test, y_pred))

    print("\nCONFUSION MATRIX")
    print(confusion_matrix(y_test, y_pred))

    print("\nEvaluation completed successfully!")


if __name__ == "__main__":
    evaluate_model()
