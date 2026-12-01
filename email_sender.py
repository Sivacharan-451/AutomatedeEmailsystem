
import os
import mimetypes
import smtplib

from dotenv import load_dotenv
from email.message import EmailMessage
from logger import logger

load_dotenv("config/.env")

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(receiver, subject, message,
               html_content=None, attachments=None):

    server = None

    try:
        if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
            raise ValueError("Email credentials are missing")

        email = EmailMessage()
        email["From"] = EMAIL_ADDRESS
        email["To"] = receiver
        email["Subject"] = subject

        email.set_content(message)

        if html_content:
            email.add_alternative(html_content, subtype="html")

        for file_path in attachments or []:

            if not os.path.isfile(file_path):
                raise FileNotFoundError(file_path)

            content_type, encoding = mimetypes.guess_type(file_path)

            if content_type is None or encoding is not None:
                content_type = "application/octet-stream"

            main_type, sub_type = content_type.split("/", 1)

            with open(file_path, "rb") as file:
                email.add_attachment(
                    file.read(),
                    maintype=main_type,
                    subtype=sub_type,
                    filename=os.path.basename(file_path)
                )

        server = smtplib.SMTP("smtp.gmail.com", 587, timeout=30)
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(email)

        logger.info(f"Email successfully submitted to {receiver}")
        return True

    except Exception:
        logger.exception(f"Failed to send email to {receiver}")
        return False

    finally:
        if server:
            try:
                server.quit()
            except Exception:
                logger.warning("SMTP connection could not be closed cleanly")
