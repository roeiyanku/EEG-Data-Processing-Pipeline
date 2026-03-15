import sqlite3

def save_features_to_db(df, db_path = "data/processed/eeg_features.db"):
    conn = sqlite3.connect(db_path)
    df.to_sql("eeg_features", conn, if_exists = "replace", index = False)
    conn.close()