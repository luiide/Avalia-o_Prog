import math

# 
# VERIFICAÇÃO DE VENCEDOR
# Recebe: 'tabuleiro' (uma lista de 9 strings representando o estado do jogo).
# Testa: Percorre as 8 combinações de vitória possíveis (3 linhas, 3 colunas, 2 diagonais).
# Devolve: A string do jogador vencedor ("X" ou "O") se houver; caso contrário, devolve None.
def verificar_vencedor(tabuleiro):
    linhas_vitoriosas = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Linhas
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Colunas
        (0, 4, 8), (2, 4, 6)             # Diagonais
    ]
    for a, b, c in linhas_vitoriosas:
        if tabuleiro[a] != "" and tabuleiro[a] == tabuleiro[b] == tabuleiro[c]:
            return tabuleiro[a]
    return None


# 
# VERIFICAÇÃO DE TABULEIRO CHEIO
# Recebe: 'tabuleiro' (lista de 9 strings).
# Devolve: True se todas as casas estiverem ocupadas (empate); False se restarem espaços.
def tabuleiro_cheio(tabuleiro):
    return "" not in tabuleiro


# ALGORITMO MINIMAX
# Recebe: 'tabuleiro', 'profundidade', 'eh_maximizando', 'jogador_ia', 'jogador_humano'.
# Devolve: Um valor numérico representando a qualidade daquela jogada.
def minimax_algoritmo(tabuleiro, profundidade, eh_maximizando, jogador_ia, jogador_humano):
    vencedor = verificar_vencedor(tabuleiro)
    
    if vencedor == jogador_ia:
        return 10 - profundidade
    elif vencedor == jogador_humano:
        return profundidade - 10
    elif tabuleiro_cheio(tabuleiro):
        return 0

    if eh_maximizando:
        melhor_pontuacao = -math.inf
        for i in range(9):
            if tabuleiro[i] == "":
                tabuleiro[i] = jogador_ia
                pontuacao = minimax_algoritmo(
                    tabuleiro, profundidade + 1, False, jogador_ia, jogador_humano
                )
                tabuleiro[i] = ""
                melhor_pontuacao = max(melhor_pontuacao, pontuacao)
        return melhor_pontuacao
    else:
        melhor_pontuacao = math.inf
        for i in range(9):
            if tabuleiro[i] == "":
                tabuleiro[i] = jogador_humano
                pontuacao = minimax_algoritmo(
                    tabuleiro, profundidade + 1, True, jogador_ia, jogador_humano
                )
                tabuleiro[i] = ""
                melhor_pontuacao = min(melhor_pontuacao, pontuacao)
        return melhor_pontuacao


#
# ESCOLHA DA MELHOR JOGADA
# Recebe: 'tabuleiro' atual, 'jogador_ia', 'jogador_humano'.
# Devolve: Tupla com a melhor posição e a lista de todas as pontuações avaliadas.
def melhor_jogada(tabuleiro, jogador_ia, jogador_humano):
    melhor_pontuacao = -math.inf
    melhor_pos = None
    avaliacoes = []

    for i in range(9):
        if tabuleiro[i] == "":
            tabuleiro[i] = jogador_ia
            
            pontuacao = minimax_algoritmo(
                tabuleiro, 0, False, jogador_ia, jogador_humano
            )
            tabuleiro[i] = ""

            avaliacoes.append((i, pontuacao))
            
            if pontuacao > melhor_pontuacao:
                melhor_pontuacao = pontuacao
                melhor_pos = i

    # CORRIGIDO: alterado de 'mejor_pos' para 'melhor_pos'
    return melhor_pos, avaliacoes