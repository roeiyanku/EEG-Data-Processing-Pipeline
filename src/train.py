import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

def train_model(db_path="data/processed/eeg_features.db"):
    conn = sqlite3.connect(db_path)
    df = pd.read_sql("SELECT * FROM eeg_features", conn)

    print(df.columns)
    conn.close()

    X = df[["mean_signal", "std_signal"]]
    print("--- DEBUGGING COLUMNS ---")
    print(df.columns.tolist())  # This shows you EXACTLY what names exist
    print("-------------------------")
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LogisticRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)

    print("Accuracy:", acc)
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    return model