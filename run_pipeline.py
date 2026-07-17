"""
Week 4 ETL Pipeline
This script reads the cleaned operational data,
prepares it, validates it and loads it into SQLite.
"""
import logging 
from datetime import datetime
import pandas as pd

from sqlalchemy import create_engine
from expectations.validate_data import validate_data

from config import (
    CSV_PATH,
    DATABASE_PATH,
    MAX_TEMPERATURE,
    MIN_PRESSURE
)

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def extract():
    """
    reads the cleaned CSV file into a pandas DataFrame.
    """

    print("\n== EXTRACT ==")
    print(f"Reading data from: {CSV_PATH}")

    df = pd.read_csv(CSV_PATH)
    
    # log after the data has been extracted 
    logging.info(f"Extracted {len(df)} rows from the CSV file.")

    print(f"Rows loaded: {len(df)}")
    print(f"Columns found: {len(df.columns)}")

    return df

def transform(df):
    """
    cleans and prepares the data before loading.
    """

    print("\n== TRANSFORM ==")

    original_rows = len(df)

    # then i remove duplicate rows
    df = df.drop_duplicates()

    # convert timestamp to datetime
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # keep only valid pressure readings
    df = df[df["Pressure_PSI"] > MIN_PRESSURE]

    # keep only temperatures below the maximum limit
    df = df[df["Temperature_C"] < MAX_TEMPERATURE]

    print(f"Rows before cleaning : {original_rows}")
    print(f"Rows after cleaning  : {len(df)}")

    #then i log the transformation results
    logging.info(
        f"Rows before cleaning: {original_rows}, "
        f"Rows after cleaning: {len(df)}"
    )

    return df

def load(df):
    """
    Loads the cleaned data into the SQLite database.
    """

    print("\n== LOAD ==")

    # i then create a connection to the SQLite database
    engine = create_engine(f"sqlite:///{DATABASE_PATH}")

    # replace the table each time the pipeline runs
    df.to_sql(
        "operations",
        engine,
        if_exists="replace",
        index=False
    )

    # log after loading has completed
    logging.info(f"Loaded {len(df)} rows into the operations table.")

    print(f"{len(df)} rows loaded into the database.")

def main():
    try: 
        start_time = datetime.now()
 
        logging.info("Pipeline started")

        data = extract()

        data = transform(data)

        print("\n== VALIDATE ==")

        if validate_data(data):

            print("Data validation passed.")

            logging.info("Data validation passed.")

            load(data)

            logging.info("Pipeline completed successfully.")

            end_time = datetime.now()

            logging.info(f"Pipeline ended at: {end_time}")

            print("\nPipeline completed successfully.")

        else:

            print("Data validation failed. Pipeline stopped.")

            logging.error("Data validation failed.")

            return


    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        print(f"\nPipeline failed: {e}")


if __name__ == "__main__":
    main()