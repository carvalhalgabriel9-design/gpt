import json
import re
import unicodedata
import time
from pathlib import Path

# ==========================================
# TALOS PUBLICO - VERSAO DEMO 1.1
# ==========================================

NOME = "TALOS PUBLICO"
VERSAO = "1.1 DEMO"

# Todos os arquivos ficam dentro da pasta Publico.
PASTA_PUBLICA = Path(__file__).resolve().parent.parent

ARQUIVO_LIVRO = (
    PASTA_PUBLICA
    / "Conhecimentos"
    / "talos_publico_livro.json"
)

# ==========================================
# CONEXAO COM ARDUINO UNO
# ==========================================

PORTA_ARDUINO = "COM3"
VELOCIDADE_ARDUINO = 9600
arduino = None


def conectar_arduino():
    global arduino

    try:
        import serial
    except ImportError:
        print("Arduino: biblioteca PySerial nao instalada.")
        print("Instale com: python -m pip install pyserial")
        return False

    try:
        arduino = serial.Serial(
            PORTA_ARDUINO,
            VELOCIDADE_ARDUINO,
            timeout=1,
            write_timeout=1
        )

        # O Arduino Uno pode reiniciar quando a porta serial e aberta.
        time.sleep(2)
        arduino.reset_input_buffer()

        print(f"Arduino Uno conectado em {PORTA_ARDUINO}.")
        return True

    except serial.SerialException as erro:
        arduino = None
        print(f"Arduino nao conectado em {PORTA_ARDUINO}: {erro}")
        print("O TALOS Publico continuara funcionando sem o Arduino.")
        return False


def desconectar_arduino():
    global arduino

    if arduino is not None:
        try:
            if arduino.is_open:
                arduino.close()
                print("Conexao com Arduino encerrada.")
        except Exception as erro:
            print("Aviso ao encerrar Arduino:", erro)

    arduino = None


def estado_arduino():
    if arduino is not None and arduino.is_open:
        return f"Conectado em {PORTA_ARDUINO}"
    return "Desconectado"


# ==========================================
# NORMALIZACAO DE TEXTO
# ==========================================

def normalizar(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)

    return "".join(
        caractere
        for caractere in texto
        if unicodedata.category(caractere) != "Mn"
    )


# ==========================================
# CARREGAR CONHECIMENTOS
# ==========================================

def carregar_livro():
    if not ARQUIVO_LIVRO.exists():
        print("ERRO: Livro público não encontrado!")
        print(ARQUIVO_LIVRO)
        return {}

    try:
        with open(ARQUIVO_LIVRO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        if not isinstance(dados, dict):
            print("ERRO: O livro público está em formato inválido.")
            return {}

        conhecimentos = {}

        for pergunta, resposta in dados.items():
            if isinstance(pergunta, str) and isinstance(resposta, str):
                conhecimentos[normalizar(pergunta)] = resposta

        return conhecimentos

    except (OSError, json.JSONDecodeError) as erro:
        print("Erro ao carregar o livro:", erro)
        return {}


# ==========================================
# SALVAR CONHECIMENTOS
# ==========================================

def salvar_livro(conhecimentos):
    try:
        ARQUIVO_LIVRO.parent.mkdir(
            parents=True,
            exist_ok=True
        )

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


# ==========================================
# CALCULADORA
# ==========================================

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


# ==========================================
# RESPONDER PERGUNTAS
# ==========================================

def responder(pergunta, conhecimentos):
    texto = normalizar(pergunta)

    resultado = calcular(texto)

    if resultado is not None:
        return resultado

    if texto == "quantos conhecimentos voce tem":
        return (
            f"Tenho {len(conhecimentos)} conhecimentos "
            "cadastrados no livro público."
        )

    if texto in conhecimentos:
        return conhecimentos[texto]

    return (
        "Ainda não conheço essa resposta. "
        "Você pode me ensinar usando a opção Ensinar Conhecimentos."
    )


# ==========================================
# ENSINAR O TALOS PUBLICO
# ==========================================

def ensinar(conhecimentos):
    print("\n=== ENSINAR O TALOS PUBLICO ===")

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
        print("Ela foi salva no livro público.")

    else:
        if resposta_anterior is None:
            conhecimentos.pop(chave, None)
        else:
            conhecimentos[chave] = resposta_anterior

        print("Não foi possível salvar o conhecimento.")


# ==========================================
# CONVERSAR
# ==========================================

def conversar(conhecimentos):
    print("\n=== CONVERSAR COM O TALOS PUBLICO ===")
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


# ==========================================
# CONSULTAR CONHECIMENTOS
# ==========================================

def mostrar_conhecimentos(conhecimentos):
    while True:
        print("\n=== LIVRO PUBLICO ===")
        print(f"Conhecimentos cadastrados: {len(conhecimentos)}")
        print("1 - Consultar")
        print("2 - Listar todos")
        print("3 - Voltar")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            pergunta = input("\nQual é sua pergunta? ").strip()
            print("\nTALOS:", responder(pergunta, conhecimentos))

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


# ==========================================
# CALCULADORA DO MENU
# ==========================================

def calculadora():
    print("\n=== CALCULADORA PUBLICA ===")
    print("Exemplo: 25 vezes 4")
    print("Digite 'voltar' para retornar ao menu.")

    while True:
        conta = input("\nConta: ").strip()

        if normalizar(conta) in ("voltar", "menu"):
            return

        resultado = calcular(conta)

        if resultado is None:
            print("Não consegui reconhecer essa conta.")
        else:
            print(resultado)


# ==========================================
# CONFIGURACOES
# ==========================================

def configuracoes(conhecimentos):
    print("\n=== SOBRE O TALOS PUBLICO ===")
    print("Nome:", NOME)
    print("Versão:", VERSAO)
    print("Conhecimentos:", len(conhecimentos))
    print("Sistema: Python para Windows")
    print("Tipo: Demonstração pública")
    print("Arduino:", estado_arduino())
    print("Porta configurada:", PORTA_ARDUINO)
    print("Velocidade serial:", VELOCIDADE_ARDUINO)
    print("\nArquivo de conhecimentos:")
    print(ARQUIVO_LIVRO)

    input("\nPressione ENTER para voltar...")


# ==========================================
# MENU PRINCIPAL
# ==========================================

def menu_principal(conhecimentos):
    while True:
        print("\n" + "=" * 44)
        print("             TALOS PUBLICO")
        print("              VERSAO DEMO")
        print("=" * 44)

        print("1 - Conversar")
        print("2 - Conhecimentos")
        print("3 - Calculadora")
        print("4 - Ensinar conhecimentos")
        print("5 - Configurações")
        print("6 - Sair")

        print("=" * 44)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            conversar(conhecimentos)

        elif opcao == "2":
            mostrar_conhecimentos(conhecimentos)

        elif opcao == "3":
            calculadora()

        elif opcao == "4":
            ensinar(conhecimentos)

        elif opcao == "5":
            configuracoes(conhecimentos)

        elif opcao == "6":
            print("\nTALOS Público: Até logo!")
            return

        else:
            print("\nOpção inválida. Escolha de 1 a 6.")


# ==========================================
# INICIAR TALOS PUBLICO
# ==========================================

def iniciar():
    conhecimentos = carregar_livro()

    if not conhecimentos:
        print("Não foi possível iniciar o TALOS Público.")
        return

    print("=" * 44)
    print("             TALOS PUBLICO")
    print("           ASSISTENTE DEMO")
    print("=" * 44)

    print("Versão:", VERSAO)
    print("Conhecimentos carregados:", len(conhecimentos))

    conectar_arduino()

    try:
        menu_principal(conhecimentos)
    finally:
        desconectar_arduino()


if __name__ == "__main__":
    try:
        iniciar()

    except KeyboardInterrupt:
        print("\nTALOS Público encerrado.")
        desconectar_arduino()
