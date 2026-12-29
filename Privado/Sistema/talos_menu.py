
import json
import random
import re
import unicodedata
from pathlib import Path

# ==================================================
# TALOS PRIVADO 2.0
# ==================================================

NOME = "TALOS"
VERSAO = "2.0"

PASTA_PRIVADA = Path(__file__).resolve().parent.parent

ARQUIVO_LIVRO = (
    PASTA_PRIVADA / "Conhecimentos" / "talos_livro.json"
)

ARQUIVO_PESCA = (
    PASTA_PRIVADA / "Jogos" / "progresso_pesca.json"
)

# ==================================================
# CONHECIMENTOS INICIAIS
# ==================================================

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
    "o que e inteligencia artificial": "Inteligência artificial permite que sistemas realizem tarefas que normalmente exigem inteligência.",
    "o que voce sabe fazer": "Posso responder conhecimentos cadastrados, fazer cálculos e aprender novas respostas.",
    "ajuda": "Use ensinar para adicionar conhecimentos ou voltar para retornar ao menu."
}


# ==================================================
# NORMALIZACAO
# ==================================================

def normalizar(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)

    return "".join(
        caractere
        for caractere in texto
        if unicodedata.category(caractere) != "Mn"
    )


# ==================================================
# SISTEMA DE CONHECIMENTOS
# ==================================================

def carregar_livro():
    conhecimentos = CONHECIMENTOS_INICIAIS.copy()

    if ARQUIVO_LIVRO.exists():
        try:
            with open(ARQUIVO_LIVRO, "r", encoding="utf-8") as arquivo:
                salvos = json.load(arquivo)

            if isinstance(salvos, dict):
                for pergunta, resposta in salvos.items():
                    if isinstance(pergunta, str) and isinstance(resposta, str):
                        conhecimentos[normalizar(pergunta)] = resposta

        except (json.JSONDecodeError, OSError):
            print("Aviso: não foi possível ler o livro de conhecimentos.")

    return conhecimentos


def salvar_livro(conhecimentos):
    try:
        ARQUIVO_LIVRO.parent.mkdir(parents=True, exist_ok=True)

        temporario = ARQUIVO_LIVRO.with_suffix(".tmp")

        with open(temporario, "w", encoding="utf-8") as arquivo:
            json.dump(
                conhecimentos,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

        temporario.replace(ARQUIVO_LIVRO)
        return True

    except OSError as erro:
        print("Erro ao salvar conhecimentos:", erro)
        return False


def ensinar(conhecimentos):
    print("\n=== ENSINAR O TALOS ===")

    pergunta = input("Qual pergunta devo aprender? ").strip()

    if not pergunta:
        print("Pergunta vazia. Nada foi cadastrado.")
        return

    resposta = input("Qual será a resposta? ").strip()

    if not resposta:
        print("Resposta vazia. Nada foi cadastrado.")
        return

    chave = normalizar(pergunta)
    resposta_anterior = conhecimentos.get(chave)

    conhecimentos[chave] = resposta

    if salvar_livro(conhecimentos):
        print("\nTALOS: Aprendi uma nova resposta!")
        print("Conhecimento salvo permanentemente.")

    else:
        if resposta_anterior is None:
            conhecimentos.pop(chave, None)
        else:
            conhecimentos[chave] = resposta_anterior

        print("Não foi possível salvar o novo conhecimento.")


# ==================================================
# CALCULADORA
# ==================================================

def calcular(texto):
    texto = normalizar(texto).replace(",", ".")

    padrao = (
        r"(-?\d+(?:\.\d+)?)\s*"
        r"(\+|mais|menos|-|vezes|\*|x|dividido por|/)\s*"
        r"(-?\d+(?:\.\d+)?)"
    )

    resultado = re.search(padrao, texto)

    if not resultado:
        return None

    a = float(resultado.group(1))
    operador = resultado.group(2)
    b = float(resultado.group(3))

    if operador in ("+", "mais"):
        valor = a + b

    elif operador in ("-", "menos"):
        valor = a - b

    elif operador in ("*", "x", "vezes"):
        valor = a * b

    elif operador in ("/", "dividido por"):
        if b == 0:
            return "Não posso dividir por zero!"

        valor = a / b

    if valor.is_integer():
        valor = int(valor)

    return f"O resultado é {valor}."


# ==================================================
# SISTEMA DE RESPOSTAS
# ==================================================

def responder(pergunta, conhecimentos):
    texto = normalizar(pergunta)

    resultado = calcular(texto)

    if resultado is not None:
        return resultado

    if texto == "quantos conhecimentos voce tem":
        return f"Tenho {len(conhecimentos)} conhecimentos cadastrados."

    if texto in conhecimentos:
        return conhecimentos[texto]

    return (
        "Ainda não tenho essa resposta. "
        "Você pode me ensinar digitando 'ensinar'."
    )


# ==================================================
# CONVERSAR
# ==================================================

def conversar(conhecimentos):
    print("\n=== CONVERSAR COM O TALOS ===")
    print("Digite 'voltar' para retornar ao menu.")
    print("Digite 'ensinar' para adicionar conhecimentos.\n")

    while True:
        pergunta = input("Você: ").strip()
        comando = normalizar(pergunta)

        if comando in ("voltar", "menu"):
            return

        if comando == "ensinar":
            ensinar(conhecimentos)
            continue

        print("TALOS:", responder(pergunta, conhecimentos))


# ==================================================
# AREA DE CONHECIMENTOS
# ==================================================

def mostrar_conhecimentos(conhecimentos):
    print("\n=== LIVRO DE CONHECIMENTOS ===")
    print(f"Total: {len(conhecimentos)} conhecimentos")

    while True:
        print("\n1 - Consultar conhecimento")
        print("2 - Listar conhecimentos")
        print("3 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            pergunta = input("Digite sua pergunta: ").strip()
            print("TALOS:", responder(pergunta, conhecimentos))

        elif opcao == "2":
            print("\n=== CONHECIMENTOS CADASTRADOS ===")

            for numero, pergunta in enumerate(
                sorted(conhecimentos.keys()), 1
            ):
                print(f"{numero}. {pergunta}")

            print(f"\nTotal: {len(conhecimentos)}")

        elif opcao == "3":
            return

        else:
            print("Opção inválida.")


# ==================================================
# CALCULADORA DO MENU
# ==================================================

def calculadora():
    print("\n=== CALCULADORA TALOS ===")
    print("Exemplo: 25 vezes 4")
    print("Digite 'voltar' para retornar.\n")

    while True:
        conta = input("Conta: ").strip()

        if normalizar(conta) in ("voltar", "menu"):
            return

        resultado = calcular(conta)

        if resultado is None:
            print("Não consegui reconhecer essa conta.")
        else:
            print(resultado)


# ==================================================
# SISTEMA DE JOGOS - PROGRESSO
# ==================================================

def progresso_inicial():
    return {
        "dinheiro": 50,
        "peixes": [],
        "pescarias": 0,
        "vara_melhorada": False
    }


def carregar_progresso_pesca():
    estado = progresso_inicial()

    if not ARQUIVO_PESCA.exists():
        return estado

    try:
        with open(ARQUIVO_PESCA, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        if not isinstance(dados, dict):
            raise ValueError("Formato de progresso inválido.")

        dinheiro = dados.get("dinheiro", 50)
        pescarias = dados.get("pescarias", 0)
        peixes = dados.get("peixes", [])

        if not isinstance(dinheiro, (int, float)) or dinheiro < 0:
            raise ValueError("Dinheiro inválido.")

        if not isinstance(pescarias, int) or pescarias < 0:
            raise ValueError("Quantidade de pescarias inválida.")

        if not isinstance(peixes, list):
            raise ValueError("Inventário inválido.")

        estado["dinheiro"] = int(dinheiro)
        estado["pescarias"] = pescarias
        estado["vara_melhorada"] = bool(
            dados.get("vara_melhorada", False)
        )

        estado["peixes"] = [
            peixe
            for peixe in peixes
            if isinstance(peixe, dict)
            and isinstance(peixe.get("nome"), str)
            and isinstance(peixe.get("valor"), (int, float))
            and peixe.get("valor", -1) >= 0
        ]

        return estado

    except (OSError, json.JSONDecodeError, ValueError) as erro:
        print("Aviso: não foi possível carregar a pesca:", erro)
        print("O progresso antigo não será apagado.")
        return estado


def salvar_progresso_pesca(estado):
    try:
        ARQUIVO_PESCA.parent.mkdir(parents=True, exist_ok=True)

        temporario = ARQUIVO_PESCA.with_suffix(".tmp")

        with open(temporario, "w", encoding="utf-8") as arquivo:
            json.dump(
                estado,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

        temporario.replace(ARQUIVO_PESCA)

        return True

    except OSError as erro:
        print("Erro ao salvar o progresso:", erro)
        return False


# ==================================================
# INVENTARIO DE PESCA
# ==================================================

def ver_inventario(estado):
    print("\n=== INVENTÁRIO DE PESCA ===")

    peixes = estado["peixes"]

    if not peixes:
        print("Você ainda não pescou nenhum peixe.")
        return

    total = 0

    for numero, peixe in enumerate(peixes, 1):
        print(
            f"{numero}. {peixe['nome']} - ${peixe['valor']}"
        )
        total += peixe["valor"]

    print(f"\nValor total dos peixes: ${total}")


# ==================================================
# LOJA DE PESCA
# ==================================================

def loja_pesca(estado):
    while True:
        print("\n=== LOJA DE PESCA ===")
        print(f"Seu dinheiro: ${estado['dinheiro']}")

        if estado["vara_melhorada"]:
            print("Vara atual: Vara melhorada")
        else:
            print("Vara atual: Vara simples")

        print("1 - Comprar vara melhorada ($100)")
        print("2 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            if estado["vara_melhorada"]:
                print("Você já possui a vara melhorada.")

            elif estado["dinheiro"] < 100:
                print("Você não tem dinheiro suficiente.")

            else:
                estado["dinheiro"] -= 100
                estado["vara_melhorada"] = True

                if salvar_progresso_pesca(estado):
                    print("Parabéns! Você comprou a vara melhorada!")
                else:
                    estado["dinheiro"] += 100
                    estado["vara_melhorada"] = False
                    print("A compra não foi salva.")

        elif opcao == "2":
            return

        else:
            print("Opção inválida.")


# ==================================================
# JOGO DE PESCA
# ==================================================

def pescar(estado):
    estado["pescarias"] += 1

    print("\nVocê lançou a vara...")

    chance = 0.78

    if estado["vara_melhorada"]:
        chance = 0.90

    if random.random() > chance:
        print("Nenhum peixe mordeu a isca!")

    else:
        peixes = [
            ("Sardinha", 10, 35),
            ("Tilápia", 20, 30),
            ("Dourado", 40, 20),
            ("Tubarão", 80, 10),
            ("Peixe raro", 150, 5)
        ]

        if estado["vara_melhorada"]:
            pesos = [20, 25, 25, 20, 10]
        else:
            pesos = [35, 30, 20, 10, 5]

        nome, valor, peso = random.choices(
            peixes,
            weights=pesos,
            k=1
        )[0]

        estado["peixes"].append({
            "nome": nome,
            "valor": valor
        })

        print(f"Você pescou: {nome}!")

    salvar_progresso_pesca(estado)


def vender_peixes(estado):
    peixes = estado["peixes"]

    if not peixes:
        print("\nVocê não tem peixes para vender.")
        return

    total = sum(peixe["valor"] for peixe in peixes)

    print(f"\nVocê vai receber ${total} pelos seus peixes.")

    estado["dinheiro"] += total
    estado["peixes"] = []

    if salvar_progresso_pesca(estado):
        print("Peixes vendidos com sucesso!")
        print(f"Seu dinheiro agora é: ${estado['dinheiro']}")

    else:
        estado["dinheiro"] -= total
        estado["peixes"] = peixes
        print("Não foi possível salvar a venda.")


def iniciar_pesca():
    estado = carregar_progresso_pesca()

    print("\n=== TALOS - JOGO DE PESCA ===")
    print("Seu progresso é carregado automaticamente.")

    while True:
        print("\n=== MENU DE PESCA ===")
        print(f"Dinheiro: ${estado['dinheiro']}")
        print(f"Peixes capturados: {len(estado['peixes'])}")
        print(f"Pescarias realizadas: {estado['pescarias']}")

        if estado["vara_melhorada"]:
            print("Vara: Melhorada")
        else:
            print("Vara: Simples")

        print("\n1 - Pescar")
        print("2 - Ver inventário")
        print("3 - Vender peixes")
        print("4 - Loja")
        print("5 - Voltar ao TALOS")

        opcao = input("\nEscolha: ").strip()

        if opcao == "1":
            pescar(estado)

        elif opcao == "2":
            ver_inventario(estado)

        elif opcao == "3":
            vender_peixes(estado)

        elif opcao == "4":
            loja_pesca(estado)

        elif opcao == "5":
            salvar_progresso_pesca(estado)
            print("\nProgresso salvo. Voltando ao TALOS...")
            return

        else:
            print("Opção inválida.")


# ==================================================
# MENU DE JOGOS
# ==================================================

def jogos():
    while True:
        print("\n=== JOGOS DO TALOS ===")
        print("1 - Jogo de pesca")
        print("2 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            iniciar_pesca()

        elif opcao == "2":
            return

        else:
            print("Opção inválida.")


# ==================================================
# CENTRAL ARDUINO
# ==================================================

def arduino():
    while True:
        print("\n=== CENTRAL ARDUINO ===")
        print("1 - Informações do Arduino Uno")
        print("2 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            print("\nTALOS - CENTRAL ARDUINO")
            print("Placa planejada: Arduino Uno")
            print("A integração serial será desenvolvida em outra etapa.")

        elif opcao == "2":
            return

        else:
            print("Opção inválida.")


# ==================================================
# CONFIGURACOES
# ==================================================

def configuracoes(conhecimentos):
    while True:
        print("\n=== CONFIGURAÇÕES DO TALOS ===")
        print(f"Nome: {NOME}")
        print(f"Versão: {VERSAO}")
        print(f"Conhecimentos: {len(conhecimentos)}")

        print("\nLivro de conhecimentos:")
        print(ARQUIVO_LIVRO)

        print("\nProgresso da pesca:")
        print(ARQUIVO_PESCA)

        print("\n1 - Verificar arquivos")
        print("2 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            print(
                "Livro encontrado:",
                ARQUIVO_LIVRO.exists()
            )
            print(
                "Progresso da pesca encontrado:",
                ARQUIVO_PESCA.exists()
            )

        elif opcao == "2":
            return

        else:
            print("Opção inválida.")


# ==================================================
# MENU PRINCIPAL
# ==================================================

def menu_principal(conhecimentos):
    while True:
        print("\n" + "=" * 44)
        print("                 TALOS")
        print("              MENU PRINCIPAL")
        print("=" * 44)

        print("1 - Conversar")
        print("2 - Conhecimentos")
        print("3 - Calculadora")
        print("4 - Jogos")
        print("5 - Arduino")
        print("6 - Configurações")
        print("7 - Sair")

        print("=" * 44)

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
            return

        else:
            print("\nOpção inválida. Escolha de 1 a 7.")


# ==================================================
# INICIALIZACAO DO TALOS
# ==================================================

def iniciar():
    conhecimentos = carregar_livro()

    print("=" * 44)
    print("                 TALOS")
    print("           ASSISTENTE PRIVADO")
    print("=" * 44)

    print(f"Versão: {VERSAO}")
    print(f"Conhecimentos carregados: {len(conhecimentos)}")
    print("Sistema de memória: Ativo")

    menu_principal(conhecimentos)


if __name__ == "__main__":
    try:
        iniciar()

    except KeyboardInterrupt:
        print("\nTALOS: Programa interrompido.")
