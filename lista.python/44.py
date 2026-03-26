numeros = []

print("Digite 10 números inteiros:")
for i in range(10):
    num = int(input(f"{i+1}º número: "))
    numeros.append(num)


print("\nNúmeros pares digitados:")
for num in numeros:
    if num % 2 == 0:
        print(num)