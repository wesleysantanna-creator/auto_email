import argparse
from .mailer import Mailer
from .data_loader import load_recipients
from .logger import setup_logger

logger = setup_logger(__name__)


def run():
    parser = argparse.ArgumentParser(description="Bulk Email Sender")
    parser.add_argument("--csv", required=True, help="Path to CSV file with recipients")
    parser.add_argument("--subject", required=True, help="Email subject")
    parser.add_argument("--body", required=True, help="Email body")

    args = parser.parse_args()

    print("Loading recipients...")
    recipients = load_recipients(args.csv)
    print(f"Recipients loaded: {len(recipients)}")
    mailer = Mailer()

    try:
        print("Connecting to mailer...")
        mailer.connect()
        print("Connected.")
        for recipient in recipients:
            print(f"Sending to {recipient['email']}...")
            mailer.send_email(recipient["email"], args.subject, context=recipient)
    finally:
        mailer.close()

if __name__ == "__main__":
    run()
