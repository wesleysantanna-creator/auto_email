import smtplib
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from .config import Config
from .logger import setup_logger
from jinja2 import Template


logger = setup_logger(__name__)

with open("templates/ubn_mentoria_template.html", encoding="utf-8") as f:
    TEMPLATE = Template(f.read())


class Mailer:
    def __init__(self):
        self.config = Config()
        self.server = None

    def connect(self):
        try:
            self.server = smtplib.SMTP(self.config.SMTP_HOST, self.config.SMTP_PORT)
            self.server.starttls()
            self.server.login(self.config.SMTP_USER, self.config.SMTP_PASSWORD)
            logger.info("Connected to SMTP server.")
        except Exception as e:
            logger.error(f"Failed to connect to SMTP server: {e}")
            raise

    def send_email(self, recipient_email: str, subject: str, context: dict):
        if not self.server:
            self.connect()

        try:
            html_body = TEMPLATE.render(**context)
            msg = MIMEMultipart()
            msg["From"] = self.config.FROM_EMAIL
            msg["To"] = recipient_email
            msg["Subject"] = subject
            msg.attach(MIMEText(html_body, "html"))

            self.server.sendmail(
                self.config.FROM_EMAIL, recipient_email, msg.as_string()
            )
            logger.info(f"Email sent to {recipient_email}")
            # Add small delay for rate limiting
            time.sleep(1)
        except Exception as e:
            logger.error(f"Failed to send email to {recipient_email}: {e}")

    def close(self):
        if self.server:
            self.server.quit()
            logger.info("SMTP connection closed.")
