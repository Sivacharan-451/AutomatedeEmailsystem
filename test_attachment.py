
from email_sender import send_email

success = send_email(
    receiver="YOUR_EMAIL@gmail.com",
    subject="Sample PDF Attachment",
    message="Hello! Please find the attached document.",
    attachments=["attachments/sample.pdf"]
)

if success:
    print("Email with attachment submitted successfully!")
else:
    print("Email sending failed. Check logs/email.log")
