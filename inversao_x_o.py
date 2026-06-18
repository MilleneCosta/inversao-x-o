# Jogo: Inversão X e O
# Objetivo:
# Transformar [X] [X] [X] [ ] [O] [O] [O]
# em          [O] [O] [O] [ ] [X] [X] [X]

def mostrar_tabuleiro(tabuleiro):
    """Mostra o tabuleiro com as posições numeradas."""
    print("\nInversão X e O")
    print("-" * 35)

    print(" 1   2   3   4   5   6   7")
    print(" ".join(f"[{casa}]" if casa != " " else "[ ]" for casa in tabuleiro))

    print("-" * 35)


def obter_movimentos_validos(tabuleiro, indice):
    """
    Retorna uma lista com os movimentos válidos da peça escolhida.

    Regras:
    - X anda para a direita.
    - O anda para a esquerda.
    - Pode andar 1 casa se estiver vazia.
    - Pode pular 1 peça se a casa depois dela estiver vazia.
    """

    movimentos = []

    # Verifica se o índice está dentro do tabuleiro
    if indice < 0 or indice >= len(tabuleiro):
        return movimentos

    peca = tabuleiro[indice]

    # Se a casa estiver vazia, não há peça para mover
    if peca == " ":
        return movimentos

    # Define a direção da peça
    if peca == "X":
        direcao = 1  # X anda para a direita
    elif peca == "O":
        direcao = -1  # O anda para a esquerda
    else:
        return movimentos

    # Movimento de 1 casa
    destino_1 = indice + direcao

    if 0 <= destino_1 < len(tabuleiro):
        if tabuleiro[destino_1] == " ":
            movimentos.append(destino_1)

    # Movimento pulando 1 peça
    meio = indice + direcao
    destino_2 = indice + (2 * direcao)

    if 0 <= destino_2 < len(tabuleiro):
        if tabuleiro[meio] != " " and tabuleiro[destino_2] == " ":
            movimentos.append(destino_2)

    return movimentos


def mover(tabuleiro, origem, destino):
    """Move uma peça da origem para o destino."""
    tabuleiro[destino] = tabuleiro[origem]
    tabuleiro[origem] = " "


def venceu(tabuleiro):
    """Verifica se o jogador venceu o jogo."""
    objetivo = ["O", "O", "O", " ", "X", "X", "X"]
    return tabuleiro == objetivo


def existem_movimentos(tabuleiro):
    """Verifica se ainda existe pelo menos uma jogada possível."""
    for indice in range(len(tabuleiro)):
        if obter_movimentos_validos(tabuleiro, indice):
            return True
    return False


def jogar():
    """Função principal do jogo."""

    tabuleiro = ["X", "X", "X", " ", "O", "O", "O"]
    movimentos_feitos = 0

    print("\nBem-vindo ao jogo Inversão X e O!")
    print("Digite a posição da peça que deseja mover.")
    print("Digite 'sair' para encerrar o jogo.")

    while True:
        mostrar_tabuleiro(tabuleiro)

        if venceu(tabuleiro):
            print("Parabéns! Você venceu o jogo!")
            print(f"Total de movimentos feitos: {movimentos_feitos}")
            break

        if not existem_movimentos(tabuleiro):
            print("Fim de jogo! Não existem mais movimentos possíveis.")
            print(f"Total de movimentos feitos: {movimentos_feitos}")
            break

        escolha = input("Escolha uma posição de 1 a 7: ").strip().lower()

        if escolha == "sair":
            print("Jogo encerrado pelo jogador.")
            break

        if not escolha.isdigit():
            print("Entrada inválida. Digite um número de 1 a 7 ou 'sair'.")
            continue

        posicao = int(escolha)

        if posicao < 1 or posicao > 7:
            print("Posição inválida. Escolha um número entre 1 e 7.")
            continue

        origem = posicao - 1

        if tabuleiro[origem] == " ":
            print("Essa posição está vazia. Escolha uma peça X ou O.")
            continue

        movimentos_validos = obter_movimentos_validos(tabuleiro, origem)

        if not movimentos_validos:
            print("Movimento inválido. Essa peça não pode se mover agora.")
            continue

        # Se só tiver um movimento possível, move automaticamente
        if len(movimentos_validos) == 1:
            destino = movimentos_validos[0]
            mover(tabuleiro, origem, destino)
            movimentos_feitos += 1
            print("Movimento realizado com sucesso!")

        # Caso existam mais movimentos possíveis
        else:
            print("Essa peça tem mais de um movimento possível:")

            for i, destino in enumerate(movimentos_validos, start=1):
                tipo = "andar" if abs(destino - origem) == 1 else "pular"
                print(f"{i} - {tipo} para a posição {destino + 1}")

            escolha_movimento = input("Escolha o movimento: ").strip()

            if not escolha_movimento.isdigit():
                print("Escolha inválida. Digite o número do movimento.")
                continue

            escolha_movimento = int(escolha_movimento)

            if escolha_movimento < 1 or escolha_movimento > len(movimentos_validos):
                print("Movimento inválido.")
                continue

            destino = movimentos_validos[escolha_movimento - 1]
            mover(tabuleiro, origem, destino)
            movimentos_feitos += 1
            print("Movimento realizado com sucesso!")


# Inicia o jogo
jogar()
