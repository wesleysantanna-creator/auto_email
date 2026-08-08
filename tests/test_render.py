from jinja2 import Environment, FileSystemLoader
import os

# Define dummy data based on the user's example
dummy_data = {
    "email": "ana713919@gmail.com",
    "nome_mentorado": "Ana Caroline Teixeira dos Santos",
    "curso": "Design de moda",
    "expectativa_mentoria": "Espero sair ao menos um pouco mais direcionada a aplicação dos meus conhecimentos, e com uma nova rede, além de expandir a minha prática de artesã para uma design ou estilista mais centrada.",
    "desafio_carreira": "Comunicação e desenvolvimento dos conhecimentos aprendidos em curso",
    "email_mentor": "virgginia.laborao@gmail.com",
    "nome_mentor": "Virgginia Laborão",
    "area_atuacao": "Marketing e Comunicação",
    "motivacao_mentor": "Sempre admirei a UBN, então fazer parte é algo que me inspira muito! Além disso, mentorias sempre impactaram positivamente minha vida, então acho muito bacana poder colaborar com o crescimento profissional de outras pessoas negras.",
    "foto_mentor": "https://via.placeholder.com/110", # Placeholder
    "foto_mentorado": "https://via.placeholder.com/110", # Placeholder
    "header_image_url": "https://via.placeholder.com/600x200",
    "logo_ubn_url": "https://via.placeholder.com/48"
}

# Setup Jinja2 environment
template_dir = "src/ubn/templates"
env = Environment(loader=FileSystemLoader(template_dir))
template = env.get_template("ubn_mentoria_template.html")

# Render
html_output = template.render(dummy_data)

# Save output
with open("test_output.html", "w", encoding="utf-8") as f:
    f.write(html_output)

print("Test rendering complete. Check 'test_output.html'.")
