numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

soma = numero1 + numero2
subtracao = numero1 - numero2
multiplicacao = numero1 * numero2
divisao = numero1 / numero2  

if numero2 != 0:
    divisao = numero1 / numero2
else:
    divisao = None  

print(f"Soma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")
if divisao is not None:
    print(f"Divisão: {divisao}")
    
else:
    print("Divisão: não é possível dividir por zero")