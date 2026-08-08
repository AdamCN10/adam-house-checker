import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

SMTP_HOST='smtp.gmail.com'
SMTP_PORT=587
SMTP_USER='adam.email.sender@gmail.com'
SMTP_PASSWORD='ovlfxuyiilylqhvh'
EMAIL_RECIPIENT='adamcandalija@gmail.com'

def send_email(items: list[str]) -> None:
    """
    Send an email with a list of items as plain text in the body,
    one item per line.
    """


    msg = MIMEMultipart()
    msg["From"] = SMTP_USER
    msg["To"] = EMAIL_RECIPIENT
    msg["Subject"] = "Viviendas en barna bajo 700€"

    body = "Posibles viviendas bajo el umbral de precio:\n\n"
    body += "\n".join(items)

    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)
