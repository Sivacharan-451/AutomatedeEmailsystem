
import schedule
import time

from bulk_email import send_bulk_emails
from logger import logger


def scheduled_bulk_email():
    logger.info("Scheduled bulk email started")

    try:
        send_bulk_emails()
        logger.info("Scheduled bulk email completed")

    except Exception:
        logger.exception("Scheduled bulk email failed")


# Schedule bulk emails every day at 09:00 AM
schedule.every().day.at("09:00").do(scheduled_bulk_email)

print("Automated Email Scheduler Started!")
print("Bulk emails are scheduled daily at 09:00 AM.")

while True:
    schedule.run_pending()
    time.sleep(60)
