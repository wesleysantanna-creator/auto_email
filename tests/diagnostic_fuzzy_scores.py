import csv
import os
from ubn.file_service import FileService


def run_diagnostic(csv_path):
    fs = FileService()

    print(f"{'CSV Name':<40} | {'Matched Path':<40}")
    print("-" * 85)

    with open(csv_path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = [name.strip() for name in reader.fieldnames]

        for row in reader:
            mentor_name = row.get("Nomes Mentores", "").strip()
            mentee_name = row.get("Nomes Mentorados", "").strip()

            mentor_path = fs.get_photo_path(mentor_name, "mentor")
            mentee_path = fs.get_photo_path(mentee_name, "mentorado")

            mentor_file = os.path.basename(mentor_path) if mentor_path else "NOT FOUND"
            mentee_file = os.path.basename(mentee_path) if mentee_path else "NOT FOUND"

            print(f"{mentor_name:<40} | {mentor_file:<40}")
            print(f"{mentee_name:<40} | {mentee_file:<40}")


if __name__ == "__main__":
    run_diagnostic("Informações Emails mentoria - Resultado.csv")
