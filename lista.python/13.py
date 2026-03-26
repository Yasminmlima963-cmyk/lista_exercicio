mes = int(input("Digite o número do mês (1 a 12): "))

if mes == 12 or mes == 1 or mes == 2:
    print("Estação: Verão")
elif mes >= 3 and mes <= 5:
    print("Estação: Outono")
elif mes >= 6 and mes <= 8:
    print("Estação: Inverno")
elif mes >= 9 and mes <= 11:
    print("Estação: Primavera")
    
else:
    print("Mês inválido")