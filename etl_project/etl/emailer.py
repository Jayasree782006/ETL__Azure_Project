import smtplib
from email.message import EmailMessage
import os

def send_email():

    sender = "jayasreemurugan78@gmail.com"

    app_password = "awdy orfq ppvp hocm"

    receiver = "jayasreemurugan78@gmail.com"

    msg = EmailMessage()

    msg["Subject"] = "ETL Pipeline Report"

    msg["From"] = sender

    msg["To"] = receiver

    msg.set_content(
        "ETL Pipeline completed successfully.\n\nReports and logs are attached."
    )

    files = [
        "reports/report.html",
        "reports/summary.png",
        "logs/etl.log"
    ]

    for file in files:

        if os.path.exists(file):

            with open(file, "rb") as f:

                file_data = f.read()

            msg.add_attachment(
                file_data,
                maintype="application",
                subtype="octet-stream",
                filename=os.path.basename(file)
            )

    with smtplib.SMTP(
        "smtp.gmail.com",
        587
    ) as server:

        server.starttls()

        server.login(
            sender,
            app_password
        )

        server.send_message(msg)

    print("✅ Email Sent Successfully")