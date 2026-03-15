from src.ingest import load_sample_dataset
from src.preprocess import basic_preprocess
from src.features import extract_basic_features
from src.database import save_features_to_db
from src.train import train_model

def main():
    raw = load_sample_dataset()
    raw = basic_preprocess(raw)

    df = extract_basic_features(raw)

    df.to_csv("data/processed/eeg_features.csv", index=False)
    save_features_to_db(df)

    print(df.head())
    print("Total rows:", len(df))
    print("Saved to CSV and SQLite database.")

    train_model()

if __name__ == "__main__":
    main()