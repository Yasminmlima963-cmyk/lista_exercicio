while True:
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    
    if numero1 > numero2:
        print("Condição atendida! O primeiro número é maior que o segundo.")
        break  
        
    else:
        print("O primeiro número não é maior. Tente novamente.")