numero_secreto = 4

while True:
    
    palpite = int(input("Adivinhe o número (entre 1 e 10): "))
    
    if palpite == numero_secreto:
        print("Parabéns! Você o numero correto é 4!")
        break  
        
    else:
        print("Errou! Tente novamente.")