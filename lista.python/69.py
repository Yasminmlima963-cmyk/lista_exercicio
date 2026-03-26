def exibir_tabuleiro(tab):
    for linha in tab:
        print(" | ".join(linha))
        print("-" * 5)

def checar_vitoria(tab, jogador):
    for i in range(3):
        if all(tab[i][j] == jogador for j in range(3)) or all(tab[j][i] == jogador for j in range(3)):
            return True
    return tab[0][0] == tab[1][1] == tab[2][2] == jogador or tab[0][2] == tab[1][1] == tab[2][0] == jogador

def jogar():
    tabuleiro = [[" " for _ in range(3)] for _ in range(3)]
    jogador = "X"
    movimentos = 0
    while True:
        exibir_tabuleiro(tabuleiro)
        try:
            linha = int(input(f"Jogador {jogador}, escolha a linha (0-2): "))
            coluna = int(input(f"Jogador {jogador}, escolha a coluna (0-2): "))
            if not (0 <= linha <= 2 and 0 <= coluna <= 2):
                print("Valores inválidos, tente novamente.")
                continue
        except ValueError:
            print("Entrada inválida, digite números entre 0 e 2.")
            continue
        if tabuleiro[linha][coluna] != " ":
            print("Espaço ocupado! Escolha outro.")
            continue
        tabuleiro[linha][coluna] = jogador
        movimentos += 1
        if checar_vitoria(tabuleiro, jogador):
            exibir_tabuleiro(tabuleiro)
            print(f"Jogador {jogador} venceu!")
            break
        if movimentos == 9:
            exibir_tabuleiro(tabuleiro)
            print("Empate!")
            break
        jogador = "O" if jogador == "X" else "X"
    reiniciar = input("Deseja jogar novamente? (s/n): ").lower()
    if reiniciar == "s":
        jogar()
    else:
        print("Obrigado por jogar!")

jogar()