
import re
import json
import unicodedata
from pathlib import Path

NOME = "TALOS"
VERSAO = "2.0"

ARQUIVO_LIVRO = (
    Path(__file__).resolve().parent.parent
    / "Conhecimentos"
    / "talos_livro.json"
)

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
    "ajuda": "Digite 'ensinar' para adicionar conhecimentos ou 'voltar' para retornar ao menu."
}


def normalizar(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    return "".join(
        c for c in texto
        if unicodedata.category(c) != "Mn"
    )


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

    if texto == "quantos conhecimentos voce tem":
        return f"Tenho {len(conhecimentos)} conhecimentos cadastrados."

    if texto in conhecimentos:
        return conhecimentos[texto]

    return "Ainda não tenho essa resposta. Você pode me ensinar digitando 'ensinar'."


def conversar(conhecimentos):
    print("\n=== CONVERSAR COM O TALOS ===")
    print("Digite 'voltar' para retornar ao menu.")
    print("Digite 'ensinar' para adicionar conhecimentos.\n")

    while True:
        pergunta = input("Você: ").strip()
        comando = normalizar(pergunta)

        if comando in ("voltar", "menu"):
            break

        if comando == "ensinar":
            ensinar(conhecimentos)
            continue

        resposta = responder(pergunta, conhecimentos)
        print("TALOS:", resposta)


def mostrar_conhecimentos(conhecimentos):
    print("\n=== LIVRO DE CONHECIMENTOS ===")
    print(f"Total de conhecimentos: {len(conhecimentos)}")
    print("Digite uma pergunta para consultar o livro.")
    print("Digite 'voltar' para retornar ao menu.\n")

    while True:
        pergunta = input("Consultar: ").strip()

        if normalizar(pergunta) in ("voltar", "menu"):
            break

        if pergunta:
            print("TALOS:", responder(pergunta, conhecimentos))


def calculadora():
    print("\n=== CALCULADORA ===")
    print("Exemplo: 25 vezes 4")
    print("Digite 'voltar' para retornar ao menu.\n")

    while True:
        conta = input("Conta: ").strip()

        if normalizar(conta) in ("voltar", "menu"):
            break

        resultado = calcular(conta)

        if resultado is None:
            print("Não consegui reconhecer essa conta.")
        else:
            print(resultado)


def jogos():
    print("\n=== JOGOS DO TALOS ===")
    print("1 - Jogo de pesca")
    print("2 - Voltar")

    opcao = input("\nEscolha: ").strip()

    if opcao == "1":
        try:
            from jogo_pesca import iniciar_pesca
            iniciar_pesca()
        except ImportError:
            print("Não foi possível encontrar o jogo de pesca.")

    elif opcao == "2":
        return

    else:
        print("Opção inválida.")


def arduino():
    print("\n=== CENTRAL ARDUINO ===")
    print("Área de integração com Arduino.")
    print("A comunicação com a placa será adicionada em uma próxima etapa.")
    input("\nPressione ENTER para voltar ao menu...")


def configuracoes(conhecimentos):
    print("\n=== CONFIGURAÇÕES ===")
    print(f"Nome: {NOME}")
    print(f"Versão: {VERSAO}")
    print(f"Conhecimentos: {len(conhecimentos)}")
    print(f"Livro: {ARQUIVO_LIVRO}")
    print("Sistema: Python para Windows")
    input("\nPressione ENTER para voltar ao menu...")


def menu_principal(conhecimentos):
    while True:
        print("\n" + "=" * 42)
        print("                 TALOS")
        print("              MENU PRINCIPAL")
        print("=" * 42)
        print("1 - Conversar")
        print("2 - Conhecimentos")
        print("3 - Calculadora")
        print("4 - Jogos")
        print("5 - Arduino")
        print("6 - Configurações")
        print("7 - Sair")
        print("=" * 42)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            conversar(conhecimentos)

        elif opcao == "2":
            mostrar_conhecimentos(conhecimentos)

        elif opcao == "3":
            calculadora()

        elif opcao == "4":
            jogos()

        elif opcao == "5":
            arduino()

        elif opcao == "6":
            configuracoes(conhecimentos)

        elif opcao == "7":
            print("\nTALOS: Até logo!")
            break

        else:
            print("\nOpção inválida. Escolha um número de 1 a 7.")


def iniciar():
    conhecimentos = carregar_livro()

    print("=" * 42)
    print("             TALOS")
    print("       ASSISTENTE PORTÁTIL")
    print("=" * 42)
    print(f"Versão: {VERSAO}")
    print(f"Conhecimentos carregados: {len(conhecimentos)}")

    menu_principal(conhecimentos)


if __name__ == "__main__":
    iniciar()
