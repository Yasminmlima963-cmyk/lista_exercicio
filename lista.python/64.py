numeros = []

for i in range(5):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

maior = max(numeros)
menor = min(numeros)


print("Maior número:", maior)
print("Menor número:", menor)