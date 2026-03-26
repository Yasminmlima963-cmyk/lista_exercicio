nota = float(input("Digite uma nota de 0 a 10: "))

if nota >= 0 and nota <= 10:
    
    if nota < 5:
        print("Nota Baixa")
    elif nota < 7:
        print("Nota Média")

    else:
        print("Nota Alta")

else:
    print("Nota inválida")