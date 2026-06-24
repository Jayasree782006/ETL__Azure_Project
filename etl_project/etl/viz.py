import os
import matplotlib.pyplot as plt

from etl.logger import logger

def generate_report(df):

    try:

        logger.info("Report Generation Started")

        os.makedirs("reports", exist_ok=True)

        html_content = f"""
        <html>
        <head>
            <title>ETL Report</title>
        </head>
        <body>

        <h1>ETL Summary Report</h1>

        <h3>Total Records : {len(df)}</h3>

        <h3>Total Columns : {len(df.columns)}</h3>

        {df.to_html(index=False)}

        </body>
        </html>
        """

        with open(
            "reports/report.html",
            "w",
            encoding="utf-8"
        ) as f:
            f.write(html_content)

        print("✅ HTML Report Generated")

        logger.info("HTML Report Generated")

        if "age" in df.columns:

            plt.figure(figsize=(8, 5))

            plt.bar(
                df["name"],
                df["age"]
            )

            plt.title("Age Distribution")
            plt.xlabel("Name")
            plt.ylabel("Age")

            plt.tight_layout()

            plt.savefig(
                "reports/summary.png"
            )

            import shutil

            shutil.copy(
                "reports/summary.png",
                "static/chart.png"
                )

            plt.close()

            print("✅ PNG Chart Generated")

            logger.info("PNG Chart Generated")

        logger.info("Report Generation Completed Successfully")

    except Exception as e:

        logger.error(f"Visualization Failed : {e}")

        print(f"❌ Visualization Error: {e}")