# ============================================================
# DAMAS NO TERMINAL - UNINASSAU - Disciplina: Coding (2a Avaliacao)
# Integrantes:
#   A - Alvaro Sollon Teixeira Araujo  -> Base (matriz, exibicao, reinicio, menu, validacao)
#   B - Elias Gustavo da Silva Pereira -> Regras (movimento, captura, promocao)
#   C - Argemiro Menescal Lima Neto    -> Fim de jogo, placar, melhor de N, estatisticas
#
# Legenda do tabuleiro:
#   "P1" / "P2" = pedra do jogador 1 / 2      "D1" / "D2" = dama do jogador 1 / 2
#   "--"        = casa escura vazia (onde as pecas andam)
#   "  "        = casa clara (nunca usada)
# Casa escura: (i + j) % 2 == 1   (i = linha, j = coluna)
# ============================================================


# ---------- BLOCO 1 (A): MATRIZ DO TABULEIRO (declarada por extenso) ----------
# Jogador 2 em cima (linhas 0 a 2), jogador 1 embaixo (linhas 5 a 7).
tabuleiro = [
    ["  ", "P2", "  ", "P2", "  ", "P2", "  ", "P2"],
    ["P2", "  ", "P2", "  ", "P2", "  ", "P2", "  "],
    ["  ", "P2", "  ", "P2", "  ", "P2", "  ", "P2"],
    ["--", "  ", "--", "  ", "--", "  ", "--", "  "],
    ["  ", "--", "  ", "--", "  ", "--", "  ", "--"],
    ["P1", "  ", "P1", "  ", "P1", "  ", "P1", "  "],
    ["  ", "P1", "  ", "P1", "  ", "P1", "  ", "P1"],
    ["P1", "  ", "P1", "  ", "P1", "  ", "P1", "  "],
]


# ---------- BLOCO 2 (C): VARIAVEIS DE PLACAR, SERIE E CONTROLE ----------
# (Argemiro: declare aqui vit1, vit2, empates, partidas, seq1, seq2,
#  maior_seq1, maior_seq2, serie, serie1, serie2, vez, rodada, vencedor, ...)
rodando = True      # controla o menu principal
entrada = ""        # texto digitado pelo usuario


# ---------- MENU PRINCIPAL (esqueleto minimo; o bloco C vai completar) ----------
while rodando == True:
    print("")
    print("===== DAMAS NO TERMINAL =====")
    print("1 - Jogar")
    print("2 - Ver regras")
    print("3 - Ver placar")
    print("4 - Sair")
    entrada = input("Escolha uma opcao: ")

    if entrada == "1":
        # ---------- BLOCO 3 (A): REINICIO DO TABULEIRO (for aninhado) ----------
        # Percorre linha por linha (i) e coluna por coluna (j) e recoloca
        # a posicao inicial: casas claras em branco, pedras do jogador 2
        # nas linhas 0 a 2, do jogador 1 nas linhas 5 a 7, resto vazio.
        for i in range(8):
            for j in range(8):
                if (i + j) % 2 == 0:
                    tabuleiro[i][j] = "  "
                elif i < 3:
                    tabuleiro[i][j] = "P2"
                elif i > 4:
                    tabuleiro[i][j] = "P1"
                else:
                    tabuleiro[i][j] = "--"

        # ---------- BLOCO 4 (A): EXIBICAO DO TABULEIRO (for aninhado) ----------
        # Esta parte ficara dentro do laco da partida e sera repetida a cada jogada.
        # Cabecalho com os numeros das colunas.
        cabecalho = "     "
        for j in range(8):
            cabecalho = cabecalho + str(j) + "    "
        print("")
        print(cabecalho)
        # Laco externo: percorre as linhas (i). Laco interno: percorre as colunas (j)
        # e acrescenta o conteudo da casa tabuleiro[i][j] ao texto da linha.
        for i in range(8):
            linha_txt = str(i) + "  |"
            for j in range(8):
                linha_txt = linha_txt + " " + tabuleiro[i][j] + " |"
            print(linha_txt)
        print("")

        # ---------- BLOCOS 5 em diante (partida: B e C) ----------
        # (validacao das coordenadas, regras, captura, vitoria e placar)
        print("(partida ainda nao implementada)")

    elif entrada == "2":
        print("Regras: em construcao.")
    elif entrada == "3":
        print("Placar: em construcao.")
    elif entrada == "4":
        print("Ate a proxima!")
        rodando = False
    else:
        print("Opcao invalida! Digite 1, 2, 3 ou 4.")
