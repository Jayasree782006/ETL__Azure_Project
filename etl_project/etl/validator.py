from etl.logger import logger

def validate(df):
    """
    Validate data quality
    """

    try:

        logger.info("Validation Started")

        print("\n========== VALIDATION REPORT ==========")

        null_count = df.isnull().sum().sum()
        duplicate_count = df.duplicated().sum()

        print(f"Null Values : {null_count}")
        print(f"Duplicate Rows : {duplicate_count}")

        if null_count > 0:
            print("⚠️ Warning: Null values found")
            logger.warning("Null values found")

        if duplicate_count > 0:
            print("⚠️ Warning: Duplicate rows found")
            logger.warning("Duplicate rows found")

        if null_count == 0 and duplicate_count == 0:
            print("✅ Data Validation Passed")
            logger.info("Data Validation Passed")

        logger.info("Validation Completed Successfully")

        return True

    except Exception as e:

        logger.error(f"Validation Failed : {e}")

        print(f"\n❌ Validation Error: {e}")

        return False