from scripts.ingest import ingest_data
from scripts.transform import clean_data
from scripts.validate import validate_data
from scripts.load import load_to_db
from scripts.query import run_queries

def run_pipeline():
    df = ingest_data()
    df = clean_data(df)

    validate_data(df)   # ⭐ new step

    load_to_db(df)
    run_queries()

if __name__ == "__main__":
    run_pipeline()
