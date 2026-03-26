valor = float(input("Digite o valor do produto: R$ "))

desconto = valor * 0.10

valor_final = valor - desconto

print(f"Valor original: R$ {valor}")
print(f"Desconto (10%): R$ {desconto}")
print(f"Valor final: R$ {valor_final}")