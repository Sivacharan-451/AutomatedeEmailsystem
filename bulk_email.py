
import os
import pandas as pd
from datetime import datetime

from email_sender import send_email
from email_validator import is_valid_email
from logger import logger


def send_bulk_emails():

    input_file = "data/recipients.xlsx"
    template_file = "templates/welcome_email.html"

    report_folder = "reports"
    os.makedirs(report_folder, exist_ok=True)

    report = []

    try:
        # Read Excel file
        df = pd.read_excel(input_file, engine="openpyxl")

        # Normalize column names
        df.columns = df.columns.astype(str).str.strip().str.lower()

        required_columns = ["name", "email", "subject", "message"]

        for column in required_columns:
            if column not in df.columns:
                raise ValueError(f"Missing required column: {column}")

        # Read HTML template
        with open(template_file, "r", encoding="utf-8") as file:
            html_template = file.read()

        # Configure attachments
        attachments = ["attachments/sample.pdf"]

        for index, row in df.iterrows():

            def clean(value):
                return "" if pd.isna(value) else str(value).strip()

            name = clean(row["name"])
            email = clean(row["email"])
            subject = clean(row["subject"])
            message = clean(row["message"])

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            try:
                if not all([name, email, subject, message]):
                    raise ValueError("One or more fields are empty")

                if not is_valid_email(email):
                    raise ValueError("Invalid email format")

                # Personalize HTML and text
                html_content = html_template.replace("{name}", name)
                personalized_message = message.replace("{name}", name)
                personalized_subject = subject.replace("{name}", name)

                success = send_email(
                    receiver=email,
                    subject=personalized_subject,
                    message=personalized_message,
                    html_content=html_content,
                    attachments=attachments
                )

                status = "SUCCESS" if success else "FAILED"

                report.append({
                    "name": name,
                    "email": email,
                    "status": status,
                    "error": "" if success else "SMTP sending failed",
                    "timestamp": timestamp
                })

            except Exception as e:

                logger.exception(f"Error processing row {index + 2}")

                report.append({
                    "name": name,
                    "email": email,
                    "status": "SKIPPED" if "Invalid email" in str(e) else "FAILED",
                    "error": str(e),
                    "timestamp": timestamp
                })

        # Generate report
        report_file = os.path.join(
            report_folder,
            "email_report.csv"
        )

        pd.DataFrame(report).to_csv(report_file, index=False)

        successful = sum(r["status"] == "SUCCESS" for r in report)
        failed = sum(r["status"] == "FAILED" for r in report)
        skipped = sum(r["status"] == "SKIPPED" for r in report)

        logger.info(
            f"Bulk email completed: {successful} successful, "
            f"{failed} failed, {skipped} skipped"
        )

        print("\nBulk email completed!")
        print("Successful:", successful)
        print("Failed:", failed)
        print("Skipped:", skipped)
        print("Report:", report_file)

    except Exception:
        logger.exception("Bulk email process failed")
        print("Bulk email process failed. Check logs/email.log")


if __name__ == "__main__":
    send_bulk_emails()
