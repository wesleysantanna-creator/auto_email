import csv
from .file_service import FileService


COLUMN_MAP = {
    "Email Mentorados": "email",
    "Nomes Mentorados": "nome_mentorado",
    "Curso": "curso",
    "O que você espera da mentoria?": "expectativa_mentoria",
    "Qual é o seu maior desafio hoje na carreira?": "desafio_carreira",
    "Emails Mentores": "email_mentor",
    "Nomes Mentores": "nome_mentor",
    "Principal área de atuação": "area_atuacao",
    "O que te motiva a se tornar mentor(a) na UBN?": "motivacao_mentor",
}


def load_recipients(filepath: str) -> list[dict]:
    fs = FileService()
    recipients = []
    with open(filepath, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        # Fix keys: strip whitespace
        reader.fieldnames = [name.strip() for name in reader.fieldnames]
        for row in reader:
            mapped = {v: row.get(k, "") for k, v in COLUMN_MAP.items()}

            # Resolve photos (local paths)
            mentor_path = fs.get_photo_path(mapped["nome_mentor"], "mentor")
            mentorado_path = fs.get_photo_path(mapped["nome_mentorado"], "mentorado")
            print(f"DEBUG: Resolved paths - Mentor: {mentor_path}, Mentorado: {mentorado_path}")
            mapped["foto_mentor_path"] = mentor_path
            mapped["foto_mentorado_path"] = mentorado_path

            # Static assets
            mapped["header_image_path"] = fs.get_common_file_path("capa")
            mapped["logo_ubn_path"] = fs.get_common_file_path("ubnlogo")

            if mapped.get("email"):
                recipients.append(mapped)
    return recipients
