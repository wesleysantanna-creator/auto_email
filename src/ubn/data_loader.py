import csv


def load_recipients(filepath: str) -> list[dict[str, str]]:
    recipients = []
    with open(filepath, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if "email" in row:
                recipients.append(row)
            else:
                # Log warning or handle differently
                pass
    return recipients
