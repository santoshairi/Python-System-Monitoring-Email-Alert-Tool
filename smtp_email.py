import smtplib
import os
from email.message import EmailMessage

def send_email_alert(subject, body):
    sender = os.getenv("EMAIL_SENDER")
    receiver = os.getenv("EMAIL_RECEIVER")
    password = os.getenv("EMAIL_PASSWORD")

    if not all([sender, receiver, password]):
        print(" Environment variables not set")
        return

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender, password)
            server.send_message(msg)
        print(" Email Alert sent successfully")

    except Exception as e:
        print(" Email failed:", e)

