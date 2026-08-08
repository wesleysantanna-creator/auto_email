from ubn.data_loader import load_recipients
from jinja2 import Environment, FileSystemLoader
import os

# Create a dummy CSV for testing
import csv

with open("test_dummy.csv", "w", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(
        [
            "Email Mentorados",
            "Nomes Mentorados",
            "Curso",
            "O que você espera da mentoria?",
            "Qual é o seu maior desafio hoje na carreira?",
            "Emails Mentores",
            "Nomes Mentores",
            "Principal área de atuação",
            "O que te motiva a se tornar mentor(a) na UBN?",
        ]
    )
    writer.writerow(
        [
            "ana713919@gmail.com",
            "Ana Caroline Teixeira dos Santos",
            "Design de moda",
            "Espero sair ao menos um pouco mais direcionada...",
            "Comunicação...",
            "virgginia.laborao@gmail.com",
            "Virgginia",
            "Marketing",
            "Admiração...",
        ]
    )

# Load recipients (this will trigger FileService)
recipients = load_recipients("test_dummy.csv")
recipient = recipients[0]

# Setup Jinja2
template_dir = os.path.join(os.path.dirname(__file__), "../src/ubn/templates")
env = Environment(loader=FileSystemLoader(template_dir))
template = env.get_template("ubn_mentoria_template.html")

# Render
html_output = template.render(**recipient)

# Save
with open("test_local_structure.html", "w", encoding="utf-8") as f:
    f.write(html_output)

print("HTML structure generated: 'test_local_structure.html'")
print(
    "NOTE: Images will NOT appear in the browser because they are set up for email attachments (cid:)."
)
