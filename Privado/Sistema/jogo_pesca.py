
import random

def iniciar_pesca():
    dinheiro = 50
    peixes = []
    pescarias = 0

    especies = [
        ("Sardinha", 10),
        ("Tilápia", 20),
        ("Dourado", 40),
        ("Tubarão", 80),
        ("Peixe raro", 150)
    ]

    print("=" * 40)
    print("          TALOS - JOGO DE PESCA")
    print("=" * 40)

    while True:
        print("\n=== MENU DE PESCA ===")
        print(f"Dinheiro: ${dinheiro}")
        print(f"Peixes capturados: {len(peixes)}")
        print("1 - Pescar")
        print("2 - Ver inventário")
        print("3 - Vender peixes")
        print("4 - Loja")
        print("5 - Voltar ao TALOS")

        opcao = input("\nEscolha: ").strip()

        if opcao == "1":
            pescarias += 1
            print("\nVocê lançou a vara...")

            if random.random() < 0.20:
                print("Nenhum peixe mordeu a isca!")
            else:
                peixe, valor = random.choice(especies)
                peixes.append((peixe, valor))
                print(f"Você pescou: {peixe}!")

        elif opcao == "2":
            print("\n=== INVENTÁRIO ===")

            if not peixes:
                print("Você ainda não pescou nenhum peixe.")
            else:
                for numero, (peixe, valor) in enumerate(peixes, 1):
                    print(f"{numero}. {peixe} - ${valor}")

        elif opcao == "3":
            if not peixes:
                print("\nVocê não tem peixes para vender.")
            else:
                total = sum(valor for peixe, valor in peixes)
                dinheiro += total
                print(f"\nVocê vendeu seus peixes por ${total}!")
                peixes.clear()

        elif opcao == "4":
            print("\n=== LOJA ===")
            print("1 - Comprar vara melhor ($100)")
            print("2 - Voltar")

            escolha = input("Escolha: ").strip()

            if escolha == "1":
                print("A loja terá melhorias na próxima atualização.")

            elif escolha == "2":
                continue

            else:
                print("Opção inválida.")

        elif opcao == "5":
            print("\nVoltando ao TALOS...")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    iniciar_pesca()
