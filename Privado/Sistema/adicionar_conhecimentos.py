import json
from pathlib import Path

arquivo = Path(r"H:\Privado\Conhecimentos\talos_livro.json")

novos = {
    "o que e html": "HTML é uma linguagem de marcação usada para estruturar páginas da internet.",
    "o que e css": "CSS é uma linguagem usada para definir a aparência e o estilo de páginas da internet.",
    "o que e javascript": "JavaScript é uma linguagem de programação usada para criar interatividade em páginas e aplicações."
}

with arquivo.open("r", encoding="utf-8") as f:
    livro = json.load(f)

adicionados = 0

for pergunta, resposta in novos.items():
    if pergunta not in livro:
        livro[pergunta] = resposta
        adicionados += 1

with arquivo.open("w", encoding="utf-8") as f:
    json.dump(livro, f, ensure_ascii=False, indent=4)

print("Etapa final concluída!")
print("Novos conhecimentos:", adicionados)
print("Total no livro:", len(livro))