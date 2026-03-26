combustivel = input("Digite o tipo de combustível (gasolina, etanol, diesel, alcool): ")

if combustivel == "gasolina":
    print("Você escolheu gasolina. Preço: R$ 6,50 por litro")
elif combustivel == "etanol":
    print("Você escolheu etanol. Preço: R$ 5,00 por litro")
elif combustivel == "diesel":
    print("Você escolheu diesel. Preço: R$ 5,80 por litro")
elif combustivel == "alcool":
    print("Você escolheu álcool. Preço: R$ 4,50 por litro")
    
else:
    print("Combustível inválido")