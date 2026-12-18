import os
import smtplib
from email.message import EmailMessage


def send_email(to_whom: str, subject: str, content: str) -> None:
    """Send mail using a Gmail app password supplied through environment variables."""
    sender_mail = os.environ.get("NEO_EMAIL")
    sender_pass = os.environ.get("NEO_EMAIL_APP_PASSWORD")
    if not sender_mail or not sender_pass:
        raise RuntimeError("Set NEO_EMAIL and NEO_EMAIL_APP_PASSWORD before sending email.")
    if not to_whom or "@" not in to_whom:
        raise ValueError("A valid recipient email address is required.")

    msg = EmailMessage()
    msg["From"] = sender_mail
    msg["To"] = to_whom
    msg["Subject"] = subject
    msg.set_content(content)

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=20) as server:
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(sender_mail, sender_pass)
        server.send_message(msg)
