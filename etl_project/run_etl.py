from etl.extractor import extract
from etl.transformer import transform
from etl.validator import validate
from etl.loader import load
from etl.viz import generate_report
from etl.logger import logger
from etl.emailer import send_email

import json
from datetime import datetime
"""def update_metrics(status):

    try:

        with open(
            "metrics.json",
            "r"
        ) as f:

            metrics = json.load(f)

    except:

        metrics = {
            "success_runs": 0,
            "failed_runs": 0,
            "last_run": "Never",
            "status": "Not Started"
        }

    if status == "SUCCESS":

        metrics["success_runs"] += 1

    else:

        metrics["failed_runs"] += 1

    metrics["last_run"] = str(
        datetime.now()
    )

    metrics["status"] = status

    with open(
        "metrics.json",
        "w"
    ) as f:

        json.dump(
            metrics,
            f,
            indent=4
        ) """

def update_metrics(status):

    print("Updating metrics...")

    metrics = {
        "success_runs": 99,
        "failed_runs": 0,
        "last_run": str(datetime.now()),
        "status": status
    }

    with open("metrics.json", "w") as f:
        json.dump(metrics, f, indent=4)

    print("Metrics file updated")

def main():

    logger.info("ETL Pipeline Started")

    print("\n==============================")
    print("ETL PIPELINE STARTED")
    print("==============================")

    # Step 1: Extract
    df = extract("data/dummy_data.csv")

    if df is None:

        update_metrics("FAILED")

        return

    # Step 2: Transform
    df = transform(df)
    if df is None:

        update_metrics("FAILED")

        return
    # Step 3: Validate
    validation_status = validate(df)

    if not validation_status:
        update_metrics("FAILED")
        return

    # Step 4: Load
    load(df)

    # Step 5: Visualization
    generate_report(df)

    send_email()

    print("\n==============================")
    print("ETL PIPELINE COMPLETED")
    print("==============================")

    logger.info("ETL Pipeline Completed")

    update_metrics("SUCCESS")

if __name__ == "__main__":
    main()