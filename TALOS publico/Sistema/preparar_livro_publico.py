import json
from pathlib import Path

origem = Path(r"H:\Privado\Conhecimentos\talos_livro.json")
destino = Path(r"H:\Publico\Conhecimentos\talos_publico_livro.json")

with open(origem, "r", encoding="utf-8") as arquivo:
    conhecimentos = json.load(arquivo)

# Excluir a informação pessoal do TALOS Privado.
publicos = {
    pergunta: resposta
    for pergunta, resposta in conhecimentos.items()
    if pergunta != "quem e o criador do talos"
}

# Cinco conhecimentos básicos da versão pública.
basicos = {
    "ola": "Olá! Eu sou o TALOS Público. Como posso ajudar?",
    "quem e voce": "Sou o TALOS Público, uma versão demonstrativa de um assistente criado em Python.",
    "qual e a capital do brasil": "A capital do Brasil é Brasília.",
    "o que e arduino": "Arduino é uma plataforma de prototipagem eletrônica programável.",
    "o que e python": "Python é uma linguagem de programação."
}

publicos.update(basicos)

if len(publicos) != 100:
    raise ValueError(
        f"Esperava 100 conhecimentos, mas encontrei {len(publicos)}."
    )

destino.parent.mkdir(parents=True, exist_ok=True)

temporario = destino.with_suffix(".tmp")

with open(temporario, "w", encoding="utf-8") as arquivo:
    json.dump(publicos, arquivo, ensure_ascii=False, indent=4)

temporario.replace(destino)

print("Livro público criado com sucesso!")
print("Total de conhecimentos:", len(publicos))
print("Arquivo:", destino)