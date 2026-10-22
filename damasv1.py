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

        # ---------- BLOCO B: VALIDACAO E MOVIMENTOS SIMPLES ----------
        jogador_atual = "P1"  # P1 inicia; a vez alterna depois de cada movimento valido.
        partida_ativa = True

        while partida_ativa:
            # ---------- BLOCO 4 (A): EXIBICAO DO TABULEIRO (for aninhado) ----------
            cabecalho = "     "
            for j in range(8):
                cabecalho = cabecalho + str(j) + "    "
            print("")
            print(cabecalho)
            # O laco externo percorre as linhas e o interno percorre as colunas.
            for i in range(8):
                linha_txt = str(i) + "  |"
                for j in range(8):
                    linha_txt = linha_txt + " " + tabuleiro[i][j] + " |"
                print(linha_txt)
            print("")

            print("Vez do jogador " + jogador_atual + ".")
            texto_linha_origem = input("Linha da origem (0 a 7, ou 'menu' para voltar): ")
            if texto_linha_origem.strip().lower() == "menu":
                partida_ativa = False
                continue

            try:
                linha_origem = int(texto_linha_origem)
                coluna_origem = int(input("Coluna da origem (0 a 7): "))
                linha_destino = int(input("Linha do destino (0 a 7): "))
                coluna_destino = int(input("Coluna do destino (0 a 7): "))
            except ValueError:
                print("Coordenadas invalidas. Digite numeros inteiros de 0 a 7.")
                continue

            if not (0 <= linha_origem <= 7 and 0 <= coluna_origem <= 7 and
                    0 <= linha_destino <= 7 and 0 <= coluna_destino <= 7):
                print("Coordenadas invalidas. Linhas e colunas devem estar entre 0 e 7.")
                continue

            peca_origem = tabuleiro[linha_origem][coluna_origem]
            if peca_origem not in ("P1", "D1", "P2", "D2") or not peca_origem.endswith(jogador_atual[1]):
                print("Origem invalida: escolha uma peca do jogador da vez.")
                continue

            if ((linha_destino + coluna_destino) % 2 != 1 or
                    tabuleiro[linha_destino][coluna_destino] != "--"):
                print("Destino invalido: escolha uma casa escura vazia.")
                continue

            deslocamento_linha = linha_destino - linha_origem
            deslocamento_coluna = coluna_destino - coluna_origem
            if peca_origem[0] == "P":
                direcao = -1 if jogador_atual == "P1" else 1
                movimento_valido = (deslocamento_linha == direcao and
                                    abs(deslocamento_coluna) == 1)
            else:  # Dama: uma casa na diagonal, para frente ou para tras.
                movimento_valido = (abs(deslocamento_linha) == 1 and
                                    abs(deslocamento_coluna) == 1)

            if not movimento_valido:
                print("Movimento invalido: pedras avancam uma casa na diagonal; damas movem uma casa em qualquer diagonal.")
                continue

            tabuleiro[linha_destino][coluna_destino] = peca_origem
            tabuleiro[linha_origem][coluna_origem] = "--"
            jogador_atual = "P2" if jogador_atual == "P1" else "P1"
            print("Movimento realizado.")

    elif entrada == "2":
        print("Regras: em construcao.")
    elif entrada == "3":
        print("Placar: em construcao.")
    elif entrada == "4":
        print("Ate a proxima!")
        rodando = False
    else:
        print("Opcao invalida! Digite 1, 2, 3 ou 4.")
