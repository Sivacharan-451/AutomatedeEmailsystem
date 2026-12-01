
# Automated Email System

## Project Overview

The Automated Email System is a Python-based application
that automates individual and bulk email communication.

It supports Excel-based recipient management, email
validation, HTML templates, file attachments, scheduling,
error logging, and analytics.

## Features

- Individual email sending using Gmail SMTP
- Bulk email sending
- Excel recipient management
- Email address validation
- Personalized email messages
- HTML email templates
- PDF and file attachments
- Automated email scheduling
- Logging and error handling
- CSV email reports
- Streamlit analytics dashboard

## Technologies Used

- Python
- Pandas
- OpenPyXL
- SMTP
- Python-dotenv
- Schedule
- Streamlit
- Matplotlib

## Project Structure

```text
AutomatedEmailSystem/
├── config/
├── data/
├── logs/
├── reports/
├── templates/
├── attachments/
├── email_sender.py
├── email_validator.py
├── bulk_email.py
├── scheduler.py
├── logger.py
├── dashboard.py
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate into the project:

```bash
cd AutomatedEmailSystem
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create `config/.env`:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

Use a Gmail App Password instead of your normal
Gmail account password.

## Execution

Run individual email testing:

```bash
python test_email.py
```

Run bulk email sending:

```bash
python bulk_email.py
```

Run scheduled email automation:

```bash
python scheduler.py
```

Launch the analytics dashboard:

```bash
streamlit run dashboard.py
```

## Analytics

The Streamlit dashboard displays:

- Total emails
- Successful emails
- Failed emails
- Skipped emails
- Email success rate
- Email status distribution

## Security

- Credentials are stored in environment variables.
- The `.env` file is excluded from Git.
- Recipient information and generated reports are excluded.

## Author

Your Name
