from email_sender import send_email

receiver = "recipient@gmail.com"

subject = "My First Automated Email"

message = """
Hello!

This email was sent automatically using Python.

Project: Automated Email System

Thank you!
"""

send_email(receiver, subject, message)