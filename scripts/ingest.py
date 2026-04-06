import pandas as pd

def ingest_data():
    df = pd.read_csv("data/raw/invoices.csv")
    print("Raw Data Loaded:")
    print(df)
    return df
