
import re
import json
import unicodedata
from pathlib import Path

NOME = "TALOS"

# O livro fica na mesma pasta do programa.
ARQUIVO_LIVRO = Path(__file__).resolve().parent.parent / "Conhecimentos" / "talos_livro.json"

CONHECIMENTOS_INICIAIS = {
    "ola": "Olá! Eu sou o TALOS. Como posso ajudar?",
    "bom dia": "Bom dia! Como posso ajudar?",
    "boa tarde": "Boa tarde! Como posso ajudar?",
    "boa noite": "Boa noite! Como posso ajudar?",
    "qual e seu nome": "Meu nome é TALOS. Sou seu assistente virtual!",
    "quem e voce": "Sou o TALOS, um assistente criado em Python.",
    "qual e a capital do brasil": "A capital do Brasil é Brasília.",
    "qual e a capital da franca": "A capital da França é Paris.",
    "quem criou voce": "Fui criado em um projeto de programação com Python e Arduino!",
    "o que e arduino": "Arduino é uma plataforma de prototipagem eletrônica programável.",
    "o que e python": "Python é uma linguagem de programação.",
    "o que e internet": "A internet é uma rede mundial que conecta computadores e dispositivos.",
    "o que e inteligencia artificial": "Inteligência artificial é uma tecnologia que permite a sistemas realizar tarefas que normalmente exigem inteligência.",
    "o que voce sabe fazer": "Posso responder conhecimentos cadastrados, fazer cálculos e aprender novas respostas.",
    "ajuda": "Digite 'ensinar' para adicionar conhecimentos ou 'sair' para encerrar."
}


def normalizar(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(
        c for c in texto
        if unicodedata.category(c) != "Mn"
    )
    return texto


def carregar_livro():
    conhecimentos = CONHECIMENTOS_INICIAIS.copy()

    if ARQUIVO_LIVRO.exists():
        try:
            with open(ARQUIVO_LIVRO, "r", encoding="utf-8") as arquivo:
                conhecimentos_salvos = json.load(arquivo)

            conhecimentos.update(conhecimentos_salvos)

        except (json.JSONDecodeError, OSError):
            print("Aviso: não foi possível ler o livro salvo.")

    return conhecimentos


def salvar_livro(conhecimentos):
    personalizados = {
        pergunta: resposta
        for pergunta, resposta in conhecimentos.items()
        if pergunta not in CONHECIMENTOS_INICIAIS
    }

    with open(ARQUIVO_LIVRO, "w", encoding="utf-8") as arquivo:
        json.dump(
            personalizados,
            arquivo,
            ensure_ascii=False,
            indent=4
        )


def calcular(texto):
    texto = normalizar(texto)

    padrao = r"(-?\d+(?:\.\d+)?)\s*(\+|mais|menos|-|vezes|\*|x|dividido por|/)\s*(-?\d+(?:\.\d+)?)"
    resultado = re.search(padrao, texto)

    if not resultado:
        return None

    a = float(resultado.group(1))
    op = resultado.group(2)
    b = float(resultado.group(3))

    if op in ("+", "mais"):
        r = a + b
    elif op in ("-", "menos"):
        r = a - b
    elif op in ("*", "x", "vezes"):
        r = a * b
    elif op in ("/", "dividido por"):
        if b == 0:
            return "Não posso dividir por zero!"
        r = a / b

    if r.is_integer():
        r = int(r)

    return f"O resultado é {r}."


def ensinar(conhecimentos):
    print("\n=== ENSINAR O TALOS ===")

    pergunta = input("Qual pergunta ele deve aprender? ").strip()

    if not pergunta:
        print("Pergunta vazia. Conhecimento não cadastrado.")
        return

    resposta = input("Qual será a resposta? ").strip()

    if not resposta:
        print("Resposta vazia. Conhecimento não cadastrado.")
        return

    chave = normalizar(pergunta)
    conhecimentos[chave] = resposta
    salvar_livro(conhecimentos)

    print("\nTALOS: Aprendi uma nova resposta!")
    print("Ela foi salva no meu livro de conhecimentos.\n")


def responder(pergunta, conhecimentos):
    texto = normalizar(pergunta)

    resultado = calcular(texto)
    if resultado is not None:
        return resultado

    if texto in conhecimentos:
        return conhecimentos[texto]

    if texto == "quantos conhecimentos voce tem":
        return f"Tenho {len(conhecimentos)} conhecimentos cadastrados."

    return "Ainda não tenho essa resposta. Você pode me ensinar digitando 'ensinar'."


def iniciar():
    conhecimentos = carregar_livro()

    print("=" * 40)
    print("              TALOS")
    print("       LIVRO DE CONHECIMENTOS")
    print("=" * 40)
    print("Olá! Eu sou o TALOS.")
    print(f"Tenho {len(conhecimentos)} conhecimentos disponíveis.")
    print("Digite 'ensinar' para me ensinar.")
    print("Digite 'ajuda' para ver os comandos.")
    print("Digite 'sair' para encerrar.\n")

    while True:
        pergunta = input("Você: ").strip()
        comando = normalizar(pergunta)

        if comando == "sair":
            print("TALOS: Até logo!")
            break

        if comando == "ensinar":
            ensinar(conhecimentos)
            continue

        resposta = responder(pergunta, conhecimentos)
        print("TALOS:", resposta)


if __name__ == "__main__":
    iniciar()
