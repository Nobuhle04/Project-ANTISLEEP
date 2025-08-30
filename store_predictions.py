import os
import sqlite3
import pandas as pd
from datetime import datetime

# Ensure data folder exists
if not os.path.exists("data"):
    os.makedirs("data")

# --- STEP 1: Create dummy CSVs 
def create_dummy_csv(path, columns):
    if not os.path.exists(path):
        df = pd.DataFrame([{c: None for c in columns}])
        df.to_csv(path, index=False)
        print(f"Created dummy CSV: {path}")

create_dummy_csv("data/blink_predictions.csv", ["timestamp", "prediction"])
create_dummy_csv("data/nod_predictions.csv", ["timestamp", "prediction"])
create_dummy_csv("data/drowsiness_confidence.csv", ["timestamp", "confidence"])

# --- STEP 2: Store predictions into SQLite ---
def store_prediction(table_name, data):
    conn = sqlite3.connect("data/predictions.db")
    cursor = conn.cursor()

    # Create table if not exists
    if table_name == "blink_predictions":
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS blink_predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                prediction TEXT
            )
        """)
    elif table_name == "nod_predictions":
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS nod_predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                prediction TEXT
            )
        """)
    elif table_name == "drowsiness_confidence":
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS drowsiness_confidence (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                confidence REAL
            )
        """)

    # Insert row
    cursor.execute(
        f"INSERT INTO {table_name} ({', '.join(data.keys())}) VALUES ({', '.join(['?'] * len(data))})",
        tuple(data.values())
    )

    conn.commit()
    conn.close()
    print(f"Stored in {table_name}: {data}")

# --- STEP 3: Example usage ---
if __name__ == "__main__":
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Example entries
    store_prediction("blink_predictions", {"timestamp": now, "prediction": "blink_detected"})
    store_prediction("nod_predictions", {"timestamp": now, "prediction": "nod_detected"})
    store_prediction("drowsiness_confidence", {"timestamp": now, "confidence": 0.87})