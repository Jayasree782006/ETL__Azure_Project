from flask import (
    Flask,
    render_template,
    request,
    redirect,
    send_file
)
import subprocess

import sqlite3
import pandas as pd
import os
import json
from flask import send_file
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

app = Flask(__name__)

USERNAME = "admin"
PASSWORD = "admin123"


def get_data():

    conn = sqlite3.connect(
        "database/etl.db"
    )

    df = pd.read_sql(
        "SELECT * FROM student_data",
        conn
    )

    conn.close()

    return df


@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        if (
            request.form["username"]
            == USERNAME
            and
            request.form["password"]
            == PASSWORD
        ):

            return redirect("/dashboard")

    return render_template(
        "login.html"
    )

@app.route("/dashboard")
def dashboard():

    df = get_data()

    with open(
        "metrics.json",
        "r"
    ) as f:

        metrics = json.load(f)

    total_runs = (
        metrics["success_runs"]
        + metrics["failed_runs"]
    )

    if total_runs > 0:

        health_score = round(
            (
                metrics["success_runs"]
                / total_runs
            ) * 100,
            2
        )

    else:

        health_score = 0

    return render_template(
        "dashboard.html",

        records=len(df),
        columns=len(df.columns),

        success_runs=metrics["success_runs"],
        failed_runs=metrics["failed_runs"],
        last_run=metrics["last_run"],
        pipeline_status=metrics["status"],

        health_score=health_score
    )


@app.route("/analytics")
def analytics():

    df = get_data()

    records = len(df)
    duplicates = df.duplicated().sum()
    nulls = df.isnull().sum().sum()

    total_rows = len(df)

    if total_rows > 0:

        quality = round(
            (
                (total_rows - duplicates)
                / total_rows
            ) * 100,
            2
        )

    else:

        quality = 0

    return render_template(
        "analytics.html",

        records=records,
        duplicates=duplicates,
        nulls=nulls,
        quality=quality
    )



@app.route("/logs")
def logs():

    log_text = ""

    if os.path.exists(
        "logs/etl.log"
    ):

        with open(
            "logs/etl.log",
            "r"
        ) as f:

            log_text = f.read()

    return render_template(
        "logs.html",
        logs=log_text
    )

    success_runs=metrics["success_runs"],
    failed_runs=metrics["failed_runs"],
    last_run=metrics["last_run"],
    pipeline_status=metrics["status"],


@app.route("/reports")
def reports():

    return render_template(
        "reports.html"
    )


@app.route("/download-report")
def download_report():

    return send_file(
        "reports/report.html",
        as_attachment=True
    )


@app.route("/download-chart")
def download_chart():

    return send_file(
        "reports/summary.png",
        as_attachment=True
    )

@app.route("/download-excel")
def download_excel():

    df = get_data()

    excel_file = "reports/student_data.xlsx"

    df.to_excel(
        excel_file,
        index=False
    )

    return send_file(
        excel_file,
        as_attachment=True
    )

@app.route("/download-pdf")
def download_pdf():

    pdf_file = "reports/ETL_Report.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    story = []

    with open(
        "metrics.json",
        "r"
    ) as f:

        metrics = json.load(f)

    df = get_data()

    story.append(
        Paragraph(
            "FutureMind ETL Report",
            styles["Title"]
        )
    )

    story.append(
        Spacer(1,12)
    )

    story.append(
        Paragraph(
            f"Total Records : {len(df)}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Total Columns : {len(df.columns)}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Pipeline Status : {metrics['status']}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Success Runs : {metrics['success_runs']}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Failed Runs : {metrics['failed_runs']}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Last Run : {metrics['last_run']}",
            styles["Normal"]
        )
    )

    doc.build(story)

    return send_file(
        pdf_file,
        as_attachment=True
    )

@app.route("/run-etl")
def run_etl():

    try:

        result = subprocess.run(
            ["python", "run_etl.py"],
            capture_output=True,
            text=True
        )

        output = result.stdout

        return f"""
        <h2>✅ ETL Pipeline Executed Successfully</h2>

        <pre>
        {output}
        </pre>

        <br>

        <a href="/dashboard">

        Back To Dashboard

        </a>
        """

    except Exception as e:

        return f"""
        <h2>❌ ETL Execution Failed</h2>

        <pre>
        {str(e)}
        </pre>
        """
    
    total_runs = (
    metrics["success_runs"]
    + metrics["failed_runs"]
    )

    if total_runs > 0:

        health_score = round(
        (
            metrics["success_runs"]
            / total_runs
        ) * 100,
        2
    )

    else:

        health_score = 0
    
    health_score=health_score

if __name__ == "__main__":
    app.run(debug=True)