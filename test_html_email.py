
from email_sender import send_email

# Read HTML template
with open(
    "templates/welcome_email.html",
    "r",
    encoding="utf-8"
) as file:
    html = file.read()

# Personalize template
html = html.replace("{name}", "Charan")

success = send_email(
    receiver="YOUR_EMAIL@gmail.com",
    subject="Welcome to Our Service",
    message="Welcome to our service, Charan!",
    html_content=html
)

if success:
    print("HTML email submitted successfully!")
else:
    print("Email sending failed. Check logs/email.log")
