import smtplib
import csv
import time
import os
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = "nuges1.62@gmail.com"
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465


def send_bulk_emails(csv_file):
    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        with open(csv_file, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                email = row["email"]

                msg = EmailMessage()
                msg["From"] = EMAIL_ADDRESS
                msg["To"] = email
                msg["Subject"] = "My cv"

                msg.set_content("Hi, here is my cv attached to this email")

                # Attach all files in attachments folder

                with open("mycv.pdf", "rb") as f:
                    file_data = f.read()
                    file_name = f.name

                msg.add_attachment(
                    file_data,
                    maintype="application",
                    subtype="octet-stream",
                    filename=file_name,
                )

                try:
                    server.send_message(msg)
                    print(f"✅ Sent to {email}")
                    time.sleep(2)  # VERY IMPORTANT (rate limit)
                except Exception as e:
                    print(f"❌ Failed to send to {email}: {e}")


if __name__ == "__main__":
    send_bulk_emails("recipients.csv")
