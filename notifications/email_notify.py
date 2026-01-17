import smtplib
from email.mime.text import MIMEText
from notifications.config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS

def send_email(to, subject, message):
    msg = MIMEText(message)
    msg["From"] = SMTP_USER
    msg["To"] = to
    msg["Subject"] = subject

    port = int(SMTP_PORT)

    server = smtplib.SMTP(SMTP_HOST, port)
    server.starttls()
    server.login(SMTP_USER, SMTP_PASS)
    server.sendmail(SMTP_USER, [to], msg.as_string())
    server.quit()