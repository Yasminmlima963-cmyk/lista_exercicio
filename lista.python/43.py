vezes = int(input("Quantas vezes deseja exibir a mensagem? "))

mensagem = input("Digite a mensagem: ")

for i in range(vezes):
    print(f"{i+1}: {mensagem}")