import smtplib
import time
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from .config import Config
from .logger import setup_logger
from jinja2 import Template


logger = setup_logger(__name__)

template_path = os.path.join(os.path.dirname(__file__), "templates", "ubn_mentoria_template.html")
with open(template_path, encoding="utf-8") as f:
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

            # Helper to attach image
            def attach_image(path, cid):
                print(f"DEBUG: Attaching image to CID {cid} from path: {path}")
                if path and os.path.exists(path):
                    with open(path, 'rb') as f:
                        img = MIMEImage(f.read())
                        img.add_header('Content-ID', f'<{cid}>')
                        # Set Content-Disposition to inline for embedding
                        img.add_header('Content-Disposition', 'inline', filename=os.path.basename(path))
                        msg.attach(img)
                else:
                    print(f"DEBUG: FAILED to attach image to CID {cid} - File not found!")

            attach_image(context.get("header_image_path"), "capa")
            attach_image(context.get("logo_ubn_path"), "logo_ubn")
            attach_image(context.get("foto_mentorado_path"), "mentorado_photo")
            attach_image(context.get("foto_mentor_path"), "mentor_photo")

            self.server.sendmail(
                self.config.FROM_EMAIL, recipient_email, msg.as_string()
            )
            logger.info(f"Email sent to {recipient_email}")
            time.sleep(1)
        except Exception as e:
            logger.error(f"Failed to send email to {recipient_email}: {e}")

    def close(self):
        if self.server:
            self.server.quit()
            logger.info("SMTP connection closed.")
