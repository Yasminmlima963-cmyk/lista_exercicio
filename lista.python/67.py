tabuleiro = [" " for _ in range(9)]

def mostrar_tabuleiro():
    print()
    print(f"{tabuleiro[0]} | {tabuleiro[1]} | {tabuleiro[2]}")
    print("--+---+--")
    print(f"{tabuleiro[3]} | {tabuleiro[4]} | {tabuleiro[5]}")
    print("--+---+--")
    print(f"{tabuleiro[6]} | {tabuleiro[7]} | {tabuleiro[8]}")
    print()

def verificar_vitoria(jogador):
    
    vitorias = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], 
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  
        [0, 4, 8], [2, 4, 6]              
    ]
    
    for combo in vitorias:
        if tabuleiro[combo[0]] == jogador and \
           tabuleiro[combo[1]] == jogador and \
           tabuleiro[combo[2]] == jogador:
            return True
    
    return False

def verificar_empate():
    return " " not in tabuleiro

def jogar():
    jogador_atual = "X"
    
    
    while True:
        mostrar_tabuleiro()
        
       
        try:
            pos = int(input(f"Jogador {jogador_atual}, escolha uma posição (1-9): ")) - 1
            
            if pos < 0 or pos > 8:
                print("Posição inválida!")
                continue
            
            
            if tabuleiro[pos] != " ":
                print("Posição já ocupada!")
                continue
            
            
            tabuleiro[pos] = jogador_atual
            
            
            if verificar_vitoria(jogador_atual):
                mostrar_tabuleiro()
                print(f"Jogador {jogador_atual} venceu!")
                break
            
            
            if verificar_empate():
                mostrar_tabuleiro()
                print("Empate!")
                break
            
            
            jogador_atual = "O" if jogador_atual == "X" else "X"
        
        except ValueError:
            print("Digite um número válido!")


jogar()