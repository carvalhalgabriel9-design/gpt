from pathlib import Path

arquivo = Path(r"H:\Privado\Sistema\talos_menu.py")
texto = arquivo.read_text(encoding="utf-8")

inicio = texto.index("def jogos():")
fim = texto.index("def arduino():", inicio)

nova_funcao = """def jogos():
    print("\\n=== JOGOS DO TALOS ===")
    print("1 - Jogo de pesca")
    print("2 - Voltar")

    opcao = input("\\nEscolha: ").strip()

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


"""

texto = texto[:inicio] + nova_funcao + texto[fim:]
arquivo.write_text(texto, encoding="utf-8")

print("Função jogos corrigida!")
print("Função arduino preservada!")