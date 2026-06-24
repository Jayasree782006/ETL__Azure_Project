import pandas as pd
from etl.logger import logger

def extract(csv_path):
    """
    Read CSV file and return DataFrame
    """

    try:

        logger.info("Extraction Started")

        df = pd.read_csv(csv_path)

        print("\n✅ Data Extracted Successfully")
        print(df.head())

        logger.info("Extraction Completed Successfully")

        return df

    except Exception as e:

        logger.error(f"Extraction Failed : {e}")

        print(f"\n❌ Extraction Error: {e}")

        return None