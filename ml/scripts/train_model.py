
import pandas as pd
import joblib

from pathlib import Path
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Project paths
ML_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = ML_ROOT / "data" / "processed" / "supply_chain_cleaned.csv"
MODEL_DIR = ML_ROOT / "models"
MODEL_FILE = MODEL_DIR / "shipment_delay_model.pkl"


def train_model():

    # 1. Load cleaned dataset
    df = pd.read_csv(DATA_FILE)

    print("SUPPLYPRESCRIPT - XGBOOST MODEL TRAINING")
    print("=" * 50)
    print("Dataset shape:", df.shape)

    # 2. Prepare date features
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["order_month"] = df["order_date"].dt.month
    df["order_day_of_week"] = df["order_date"].dt.dayofweek

    # 3. Select input features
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

    # Actual delivery information and target-derived columns
    # are intentionally excluded to prevent data leakage.

    categorical_features = [
        "origin",
        "destination",
        "shipping_mode"
    ]

    numeric_features = [
        "scheduled_shipping_days",
        "quantity",
        "order_value",
        "order_month",
        "order_day_of_week"
    ]

    # 4. Preprocess categorical and numeric features
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                OneHotEncoder(handle_unknown="ignore"),
                categorical_features
            ),
            ("numeric", "passthrough", numeric_features)
        ]
    )

    # 5. Split training and testing data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("\nTraining records:", len(X_train))
    print("Testing records:", len(X_test))

    # 6. Create XGBoost classifier
    xgb_model = XGBClassifier(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric="logloss",
        tree_method="hist",
        random_state=42,
        n_jobs=-1
    )

    # 7. Build complete ML pipeline
    model_pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", xgb_model)
        ]
    )

    # 8. Train model
    print("\nTraining XGBoost model...")
    model_pipeline.fit(X_train, y_train)

    # 9. Make predictions
    y_pred = model_pipeline.predict(X_test)

    # 10. Evaluate model
    accuracy = accuracy_score(y_test, y_pred)

    print("\nMODEL EVALUATION")
    print("=" * 50)
    print(f"Accuracy: {accuracy * 100:.2f}%")

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    # 11. Save trained model
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model_pipeline, MODEL_FILE)

    print("\nModel training completed successfully!")
    print("Saved model:", MODEL_FILE)


if __name__ == "__main__":
    train_model()
