nomes = []

while True:
    print("\n--- MENU DE CADASTRO ---")
    print("1 - Cadastrar nome")
    print("2 - Atualizar nome")
    print("3 - Excluir nome")
    print("4 - Listar todos")
    print("5 - Sair")
    
    opcao = input("\nEscolha uma opção: ")

    # 1. CADASTRAR
    if opcao == '1':
        nome = input("Digite o nome para cadastrar: ")
        nomes.append(nome)
        print(f"Sucesso: '{nome}' foi cadastrado.")

    # 2. ATUALIZAR
    elif opcao == '2':
        antigo = input("Digite o nome que deseja atualizar: ")
        if antigo in nomes:
            novo = input("Digite o novo nome: ")
            indice = nomes.index(antigo)
            nomes[indice] = novo
            print(f"Sucesso: '{antigo}' alterado para '{novo}'.")
        else:
            print("Erro: Nome não encontrado.")

    # 3. EXCLUIR
    elif opcao == '3':
        nome_excluir = input("Digite o nome para excluir: ")
        if nome_excluir in nomes:
            nomes.remove(nome_excluir)
            print(f"Sucesso: '{nome_excluir}' foi removido.")
        else:
            print("Erro: Nome não encontrado.")

    # 4. LISTAR
    elif opcao == '4':
        if not nomes:
            print("A lista está vazia.")
        else:
            print("\nNomes cadastrados:")
            for i, n in enumerate(nomes, 1):
                print(f"{i}. {n}")

    # 5. SAIR
    elif opcao == '5':
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida!")
        continue

    # Pergunta se deseja continuar
    continuar = input("\nDeseja realizar outra operação? (s/n): ").lower()
    if continuar != 's':
        print("Encerrando o programa...")
        break