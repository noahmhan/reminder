import smtplib
import datetime as dt
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

import os;
from dotenv import load_dotenv


load_dotenv()

EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')
TO_EMAILS = [e for e in os.getenv('TO_EMAILS', EMAIL_ADDRESS or '').split(',')]


today = dt.date.today()
deadline = dt.date(2026, 10, 24)
td = deadline - today

def send_email(subject: str, body: str) -> None:
    try:
        if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
            raise Exception("no email address or email password in .env")

        msg = MIMEMultipart()
        msg['Subject'] = subject
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = ''.join(TO_EMAILS)
        msg.attach(MIMEText(body, 'plain'))

        s = smtplib.SMTP('smtp.gmail.com', 587)
        s.starttls()
        s.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        s.sendmail(EMAIL_ADDRESS, TO_EMAILS, msg.as_string())
        s.quit()
        print('email sent')
    except Exception as e:
        print(f'Exception: {e}')

subject = 'CANCEL subscription for Cursor and Perplexity!'
body = f"Cancel subscription for Cursor and Perplexity by {deadline}. Today's date: {today}. Days left to cancel: {td}"
send_email(subject, body)