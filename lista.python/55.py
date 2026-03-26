while True:
    numero = float(input("Digite um número maior que 100: "))
    
    if numero > 100:
        print("Número válido digitado!")
        break 
        
    else:
        print("Número está inválido. Tente novamente.")