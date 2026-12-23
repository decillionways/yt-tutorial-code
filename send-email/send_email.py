import os, smtplib, ssl
from email.message import EmailMessage

me = "you@example.com"

msg = EmailMessage()
msg["From"] = me
msg["To"] = "friend@example.com"
msg["Subject"] = "Hello from Python"
msg.set_content(
    "Sent by my own code!"
)

key = os.environ["APP_PASSWORD"]
tls = ssl.create_default_context()
with smtplib.SMTP_SSL(
    "smtp.gmail.com", 465,
    context=tls,
) as server:
    server.login(me, key)
    server.send_message(msg)

print("Email sent!")
