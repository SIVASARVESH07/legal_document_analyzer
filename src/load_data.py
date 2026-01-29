import pandas as pd

def load_dataset(file_path):
    try:
        df = pd.read_csv("legal_data/data.csv")
        print("Dataset loaded successfully")
        print("Total documents:", len(df))
        return df
    except Exception as e:
        print("Error loading dataset:", e)
        return None
