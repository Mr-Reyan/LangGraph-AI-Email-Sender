import os
import smtplib

from email.message import EmailMessage
from dotenv import load_dotenv

from state import EmailState

load_dotenv()


def send_email(state: EmailState):

    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")

    recipient = state['recipient']

    msg = EmailMessage()

    msg["From"] = sender
    msg["To"] = recipient

    email_content = state["email"]

    lines = email_content.strip().split("\n")

    subject = 'Request'

    if lines and lines[0].lower().startswith("subject:"):
        subject = lines[0].split(":", 1)[1].strip()
        body = "\n".join(lines[1:]).strip()
    else:
        body = email_content

    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)

    print("Email sent successfully!")

    return {
        "approved": True
    }