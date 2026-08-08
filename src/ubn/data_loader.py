import csv


COLUMN_MAP = {
    "Email Mentorados": "email",
    "Nomes Mentorados": "nome_mentorado",
    "Curso": "curso",
    "O que você espera da mentoria?": "expectativa_mentoria",
    "Qual é o seu maior desafio hoje na carreira?": "desafio_carreira",
    "Emails Mentores": "email_mentor",  # se precisar
    "Nomes Mentores": "nome_mentor",
    "Principal área de atuação": "area_atuacao",
    "O que te motiva a se tornar mentor(a) na UBN?": "motivacao_mentor",
    "foto_mentor": "foto_mentor",
    "foto_mentorado": "foto_mentorado",
}

def load_recipients(filepath: str) -> list[dict]:
    recipients = []
    with open(filepath, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            mapped = {v: row.get(k, "") for k, v in COLUMN_MAP.items()}
            mapped["header_image_url"] = "https://.../capa.jpg"
            mapped["logo_ubn_url"] = "https://.../logo_ubn.png"
            if mapped.get("email"):
                recipients.append(mapped)
    return recipients
