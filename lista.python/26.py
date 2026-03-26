numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

if numero1 % 5 == 0 and numero2 % 5 == 0:
    print(f"Os números {numero1} e {numero2} são múltiplos de 5")
    
else:
    print(f"Nenhum dos números {numero1} e {numero2} são múltiplos de 5")