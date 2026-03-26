estado = input("Digite seu estado civil (solteiro, casado, divorciado, viúvo): ")

if estado == "solteiro":
    print("Você está solteiro!")
elif estado == "casado":
    print("Você está casado!")
elif estado == "divorciado":
    print("Você está divorciado!")
elif estado == "viúvo":
    print("Você está viúvo!")
    
else:
    print("Estado civil inválido")