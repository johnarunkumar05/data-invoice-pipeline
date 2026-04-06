import pandas as pd
def clean_data(df):
    df["amount"] = df["amount"].fillna(0)

    df["date"] = pd.to_datetime(df["date"])

    df["client"] = df["client"].str.upper()

    # ✅ Convert Timestamp to string for SQLite
    df["date"] = df["date"].dt.strftime("%Y-%m-%d")

    print("Cleaned Data:")
    print(df)

    return df

