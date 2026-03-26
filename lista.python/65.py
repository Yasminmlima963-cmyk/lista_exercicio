numeros = []

for i in range(5):
    num = float(input(f"Digite o {i+1}º número: "))
    
    
    numeros.append(num)

maior = numeros[0]
menor = numeros[0]

for numero in numeros:
    if numero > maior:
        maior = numero 
    
    if numero < menor:
        menor = numero  

print("Maior número:", maior)
print("Menor número:", menor)