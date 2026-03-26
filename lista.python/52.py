senha_correta = "1234"

while True:
    senha = input("Digite a senha: ")
    
    if senha == senha_correta:
        print("Acesso permitido!")
        break  
        
    else:
        print("A senha está incorreta, tente novamente.")