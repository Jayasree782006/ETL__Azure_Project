from etl.logger import logger

def transform(df):
    """
    Clean and transform data
    """

    try:

        logger.info("Transformation Started")

        df.columns = df.columns.str.lower()
        df.columns = df.columns.str.strip()

        print("\n✅ Data Transformed Successfully")
        print(df.head())

        logger.info("Transformation Completed Successfully")

        return df

    except Exception as e:

        logger.error(f"Transformation Failed : {e}")

        print(f"\n❌ Transformation Error: {e}")

        return None