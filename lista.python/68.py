alunos = {}
proxima_matricula = 100

while True:
    print("--- MENU DE CADASTRO ---")
    print("1-Cadastrar | 2-Atualizar | 3-Excluir | 4-Listar | 5-Buscar | 0-Sair")
    
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        email = input("E-mail: ")
        nasc = input("Data de Nascimento: ")
        
        if nome and email and nasc:
            matricula = str(proxima_matricula)
            alunos[matricula] = {"nome": nome, "email": email, "nasc": nasc}
            proxima_matricula += 1
            print(f"Sucesso! Matrícula gerada: {matricula}")

        else:
            print(" Erro: Todos os campos são obrigatórios.")


    elif opcao == "2":
        mat = input("Digite a matrícula para atualizar: ")
        if mat in alunos:
            alunos[mat]["nome"] = input(f"Novo nome ({alunos[mat]['nome']}): ")
            print("✅ Dados atualizados!")

        else:
            print("Matrícula não encontrada.")

    elif opcao == "3":
        mat = input("Digite a matrícula para excluir: ")
        if mat in alunos:
            del alunos[mat]
            print("Registro removido.")
        else:
            print("Matrícula inválida.")


    elif opcao == "4":
        if not alunos:
            print("Nenhum aluno cadastrado.")
        else:
            print("--- LISTA DE ALUNOS ---")
            for m, dados in alunos.items():
                print(f"Mat: {m} | Nome: {dados['nome']} | E-mail: {dados['email']}")

    elif opcao == "5":
        mat = input("Digite a matrícula: ")
        if mat in alunos:
            aluno = alunos[mat]
            print(f"Resultado: {aluno['nome']} - Nasc em: {aluno['nasc']}")
        else:
            print("Não encontrado.")

    elif opcao == "0":
        print("Encerrando...")
        break

    else:
        print("Opção inválida!")
        continue

    resp = input("\nDeseja realizar outra operação? (s/n): ").lower()
    if resp != 's':
        print("Sistema finalizado.")
        break