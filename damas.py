# ============================================================
# DAMAS NO TERMINAL - UNINASSAU - Disciplina: Coding (2a Avaliacao)
# Integrantes:
#   A - Alvaro Sollon Teixeira Araujo  -> Base (matriz, exibicao, reinicio, menu, leitura validada)
#   B - Elias Gustavo da Silva Pereira -> Regras (movimento, captura, promocao)
#   C - Argemiro Menescal Lima Neto    -> Fim de jogo, placar, melhor de N, estatisticas
# ============================================================

# ---------- BLOCO 1 (A): MATRIZ DO TABULEIRO ----------
# A matriz tabuleiro e uma lista de 8 listas (as linhas), e cada linha tem 8 textos (as colunas).
# tabuleiro[L][C] acessa a casa da linha L e da coluna C (L e C vao de 0 a 7).
# Legenda: "◉" = pedra do jogador 1 (P1); "○" = pedra do jogador 2 (P2); "D1"/"D2" = dama; "-" = casa escura vazia; " " = casa clara (nunca usada).
tabuleiro = [
    [" ", "○", " ", "○", " ", "○", " ", "○"],
    ["○", " ", "○", " ", "○", " ", "○", " "],
    [" ", "○", " ", "○", " ", "○", " ", "○"],
    ["-", " ", "-", " ", "-", " ", "-", " "],
    [" ", "-", " ", "-", " ", "-", " ", "-"],
    ["◉", " ","◉", " ", "◉", " ","◉", " "],
    [" ", "◉"," ", "◉", " ", "◉"," ", "◉"],
    ["◉", " ","◉", " ", "◉", " ","◉", " "]
]

# ---------- BLOCO 2: VARIAVEIS DE CONTROLE E PLACAR ----------
vit1 = 0              # vitorias acumuladas do jogador 1
vit2 = 0              # vitorias acumuladas do jogador 2
empates = 0           # empates acumulados na sessao
partidas = 0          # quantidade de partidas encerradas
seq1 = 0              # sequencia atual de vitorias do jogador 1
seq2 = 0              # sequencia atual de vitorias do jogador 2
maior_seq1 = 0        # maior sequencia de vitorias do jogador 1
maior_seq2 = 0        # maior sequencia de vitorias do jogador 2
serie = 0             # 0 = avulsa, 3 = melhor de 3, 5 = melhor de 5
serie1 = 0            # vitorias do jogador 1 na serie atual
serie2 = 0            # vitorias do jogador 2 na serie atual
vencedor = 0          # 0 = empate, 1 = jogador 1, 2 = jogador 2
pecas1 = 12           # quantidade atual de pecas do jogador 1
pecas2 = 12           # quantidade atual de pecas do jogador 2
sem_captura = 0       # jogadas validas seguidas sem captura
rodada = 1            # numero da jogada valida atual
rodando = True        # controla o menu principal
entrada = ""          # texto digitado no menu

while rodando == True:
    print("")
    print("===== DAMAS NO TERMINAL =====")
    print("1 - Jogar")
    print("2 - Ver regras")
    print("3 - Ver placar")
    print("4 - Sair")
    entrada = input("Escolha uma opcao: ")

    if entrada == "1":
        # ---------- BLOCO 3 (C): ESCOLHA DO MODO ----------
        modo_valido = False
        while modo_valido == False:
            print("")
            print("1 - Partida avulsa")
            print("2 - Melhor de 3")
            print("3 - Melhor de 5")
            entrada_modo = input("Escolha o modo: ")
            if entrada_modo == "1":
                serie = 0
                modo_valido = True
            elif entrada_modo == "2":
                serie = 3
                modo_valido = True
            elif entrada_modo == "3":
                serie = 5
                modo_valido = True
            else:
                print("Opcao invalida! Digite 1, 2 ou 3.")

        serie1 = 0
        serie2 = 0
        jogar_novamente = True

        while jogar_novamente == True:
            # ---------- BLOCO 4 (A): REINICIO DO TABULEIRO (FOR ANINHADO) ----------
            # for aninhado do reinicio: o laco de fora (L) percorre as 8 linhas e o de dentro (C) percorre as 8 colunas,
            # visitando as 64 casas, de tabuleiro[0][0] ate tabuleiro[7][7].
            # Em cada casa: (L + C) % 2 == 0 e casa clara (fica em branco); nas casas escuras, as linhas 0 a 2
            # recebem pedras do P2 ("○"), as linhas 5 a 7 recebem pedras do P1 ("◉") e as linhas 3 e 4 ficam vazias ("-").
            for L in range(8):
                for C in range(8):
                    if (L + C) % 2 == 0:
                        tabuleiro[L][C] = " "
                    elif L < 3:
                        tabuleiro[L][C] = "○"
                    elif L > 4:
                        tabuleiro[L][C] = "◉"
                    else:
                        tabuleiro[L][C] = "-"

            # ---------- BLOCO 5 (C): INICIALIZACAO DA PARTIDA ----------
            jogador_atual = "P1"
            partida_ativa = True
            vencedor = 0
            pecas1 = 12
            pecas2 = 12
            sem_captura = 0
            rodada = 1

            # ---------- BLOCO 8 (B): ESTADO DA CAPTURA MULTIPLA ----------
            continua = False
            lf = -1
            cf = -1

            while partida_ativa == True:
                # ---------- BLOCO 6 (A): EXIBICAO DO TABULEIRO (FOR ANINHADO) ----------
                print("")
                # Cabecalho com as letras das colunas (A a H), alinhadas com o simbolo de cada casa.
                print("     A   B   C   D   E   F   G   H")
                # for aninhado da exibicao: o laco de fora (L) percorre as linhas; para cada linha, o laco de dentro (C)
                # percorre as colunas e acrescenta o conteudo de tabuleiro[L][C] ao texto da linha (linha_txt).
                # Ao fim das 8 colunas, a linha pronta e impressa com o numero da linha na frente.
                for L in range(8):
                    linha_txt = str(L) + "  |"
                    for C in range(8):
                        # Pedras e casas vazias ocupam 1 caractere e as damas (D1/D2) ocupam 2: o if/else mantem as colunas alinhadas.
                        if tabuleiro[L][C] == "D1" or tabuleiro[L][C] == "D2":
                            linha_txt = linha_txt + " " + tabuleiro[L][C] + "|"
                        else:
                            linha_txt = linha_txt + " " + tabuleiro[L][C] + " |"
                    print(linha_txt)
                print("")
                print("Rodada " + str(rodada) + " - Vez do jogador " + jogador_atual + ".")

                # ---------- BLOCO 7 (A): LEITURA E VALIDACAO DAS COORDENADAS ----------
                sair_menu = False
                # Coordenadas de origem e destino: -1 significa que ainda nao foram lidas.
                lo = -1
                co = -1
                ld = -1
                cd = -1

                # Leitura e validacao da Origem (Coluna A-H / Linha 0-7)
                # Cada valida_... e uma flag (True/False): o while repete a pergunta ate a entrada ser valida.
                valida_orig = False
                while valida_orig == False:
                    ent_orig = input("Origem coluna (A a H) ou 'menu': ")
                    if ent_orig == "menu" or ent_orig == "MENU":
                        valida_orig = True
                        sair_menu = True
                    else:
                        if ent_orig == "A" or ent_orig == "a":
                            co = 0
                            valida_orig = True
                        elif ent_orig == "B" or ent_orig == "b":
                            co = 1
                            valida_orig = True
                        elif ent_orig == "C" or ent_orig == "c":
                            co = 2
                            valida_orig = True
                        elif ent_orig == "D" or ent_orig == "d":
                            co = 3
                            valida_orig = True
                        elif ent_orig == "E" or ent_orig == "e":
                            co = 4
                            valida_orig = True
                        elif ent_orig == "F" or ent_orig == "f":
                            co = 5
                            valida_orig = True
                        elif ent_orig == "G" or ent_orig == "g":
                            co = 6
                            valida_orig = True
                        elif ent_orig == "H" or ent_orig == "h":
                            co = 7
                            valida_orig = True
                        else:
                            print("Coluna invalida! Digite de A a H.")

                if sair_menu == False:
                    valida_lin = False
                    while valida_lin == False:
                        ent_lin = input("Origem linha (0 a 7): ")
                        # Linha: o texto digitado so e aceito se for IGUAL a "0", "1", ..., "7" (str(n)). Letra, simbolo, campo vazio
                        # e numero fora de 0 a 7 nunca coincidem; entao o programa avisa e pergunta de novo, sem try/except.
                        for n in range(8):
                            if ent_lin == str(n):
                                lo = n
                                valida_lin = True
                        if valida_lin == False:
                            print("Linha invalida! Digite um numero de 0 a 7.")

                    # Leitura e validacao do Destino
                    valida_dcol = False
                    while valida_dcol == False:
                        ent_dcol = input("Destino coluna (A a H): ")
                        if ent_dcol == "A" or ent_dcol == "a":
                            cd = 0
                            valida_dcol = True
                        elif ent_dcol == "B" or ent_dcol == "b":
                            cd = 1
                            valida_dcol = True
                        elif ent_dcol == "C" or ent_dcol == "c":
                            cd = 2
                            valida_dcol = True
                        elif ent_dcol == "D" or ent_dcol == "d":
                            cd = 3
                            valida_dcol = True
                        elif ent_dcol == "E" or ent_dcol == "e":
                            cd = 4
                            valida_dcol = True
                        elif ent_dcol == "F" or ent_dcol == "f":
                            cd = 5
                            valida_dcol = True
                        elif ent_dcol == "G" or ent_dcol == "g":
                            cd = 6
                            valida_dcol = True
                        elif ent_dcol == "H" or ent_dcol == "h":
                            cd = 7
                            valida_dcol = True
                        else:
                            print("Coluna invalida! Digite de A a H.")

                    valida_dlin = False
                    while valida_dlin == False:
                        ent_dlin = input("Destino linha (0 a 7): ")
                        for n in range(8):
                            if ent_dlin == str(n):
                                ld = n
                                valida_dlin = True
                        if valida_dlin == False:
                            print("Linha invalida! Digite um numero de 0 a 7.")

                if sair_menu == True:
                    partida_ativa = False
                    jogar_novamente = False

                # ---------- BLOCO 8 (B): REGRAS, MOVIMENTO E CAPTURA ----------
                mov_ok = False
                capturou = False
                deve_capturar = False
                captura_continuacao_erro = False

                if sair_menu == False:
                    # Procura capturas disponíveis nas quatro diagonais do jogador.
                    for i in range(8):
                        for j in range(8):
                            p = tabuleiro[i][j]
                            peca_propria = False
                            if jogador_atual == "P1":
                                if p == "◉" or p == "D1":
                                    peca_propria = True
                            else:
                                if p == "○" or p == "D2":
                                    peca_propria = True

                            if peca_propria == True:
                                for a in range(2):
                                    for b in range(2):
                                        di = 2 * a - 1
                                        dj = 2 * b - 1
                                        lm = i + di
                                        cm = j + dj
                                        lf_cand = i + 2 * di
                                        cf_cand = j + 2 * dj

                                        # Confere todos os limites antes de consultar a matriz.
                                        if lm >= 0 and lm < 8 and cm >= 0 and cm < 8 and lf_cand >= 0 and lf_cand < 8 and cf_cand >= 0 and cf_cand < 8:
                                            p_meio = tabuleiro[lm][cm]
                                            p_destino_captura = tabuleiro[lf_cand][cf_cand]
                                            adversaria = False
                                            if jogador_atual == "P1":
                                                if p_meio == "○" or p_meio == "D2":
                                                    adversaria = True
                                            else:
                                                if p_meio == "◉" or p_meio == "D1":
                                                    adversaria = True
                                            if adversaria == True and p_destino_captura == "-":
                                                deve_capturar = True

                    coord_ok = True
                    if lo < 0 or lo > 7 or co < 0 or co > 7 or ld < 0 or ld > 7 or cd < 0 or cd > 7:
                        coord_ok = False

                    if coord_ok == False:
                        print("Coordenadas invalidas: use linhas e colunas de 0 a 7.")
                    else:
                        p_orig = tabuleiro[lo][co]
                        p_dest = tabuleiro[ld][cd]

                        origem_ok = False
                        if jogador_atual == "P1":
                            if p_orig == "◉" or p_orig == "D1":
                                origem_ok = True
                        else:
                            if p_orig == "○" or p_orig == "D2":
                                origem_ok = True

                        if continua == True and (lo != lf or co != cf):
                            captura_continuacao_erro = True
                            origem_ok = False

                        if origem_ok == False:
                            if captura_continuacao_erro == True:
                                print("Captura multipla obrigatoria: continue com a mesma peca.")
                            else:
                                print("Origem invalida: escolha uma peca do jogador da vez.")
                        elif (ld + cd) % 2 != 1 or p_dest != "-":
                            print("Destino invalido: escolha uma casa escura vazia.")
                        else:
                            dl = ld - lo
                            dc = cd - co

                            adl = dl
                            if adl < 0:
                                adl = adl * -1

                            adc = dc
                            if adc < 0:
                                adc = adc * -1

                            captura_ok = False
                            movimento_simples = False

                            if adl == 2 and adc == 2:
                                lm = lo + dl // 2
                                cm = co + dc // 2
                                p_meio = tabuleiro[lm][cm]
                                if jogador_atual == "P1":
                                    if p_meio == "○" or p_meio == "D2":
                                        captura_ok = True
                                else:
                                    if p_meio == "◉" or p_meio == "D1":
                                        captura_ok = True

                            if adl == 1 and adc == 1:
                                if p_orig == "◉":
                                    if dl == -1:
                                        movimento_simples = True
                                elif p_orig == "○":
                                    if dl == 1:
                                        movimento_simples = True
                                else:
                                    movimento_simples = True

                            if continua == True and captura_ok == False:
                                print("Captura multipla obrigatoria: escolha uma nova captura com a mesma peca.")
                            elif deve_capturar == True and captura_ok == False:
                                print("Captura obrigatoria: escolha uma jogada que capture uma peca adversaria.")
                            elif captura_ok == True:
                                mov_ok = True
                                capturou = True
                            elif movimento_simples == True:
                                mov_ok = True
                            elif adl == 2 and adc == 2:
                                print("Captura invalida: salte uma peca adversaria para uma casa vazia.")
                            else:
                                print("Movimento invalido: pedras avancam uma casa na diagonal.")

                            if mov_ok == True:
                                tabuleiro[ld][cd] = p_orig
                                tabuleiro[lo][co] = "-"
                                if capturou == True:
                                    tabuleiro[lm][cm] = "-"

                                promoveu = False
                                if p_orig == "◉" and ld == 0:
                                    tabuleiro[ld][cd] = "D1"
                                    promoveu = True
                                elif p_orig == "○" and ld == 7:
                                    tabuleiro[ld][cd] = "D2"
                                    promoveu = True

                                print("Movimento realizado.")
                                if promoveu == True:
                                    print("Peca promovida a dama!")

                                continua = False
                                lf = -1
                                cf = -1

                                if capturou == True and promoveu == False:
                                    for a in range(2):
                                        for b in range(2):
                                            di = 2 * a - 1
                                            dj = 2 * b - 1
                                            lm = ld + di
                                            cm = cd + dj
                                            lf_cand = ld + 2 * di
                                            cf_cand = cd + 2 * dj

                                            if lm >= 0 and lm < 8 and cm >= 0 and cm < 8 and lf_cand >= 0 and lf_cand < 8 and cf_cand >= 0 and cf_cand < 8:
                                                p_meio = tabuleiro[lm][cm]
                                                p_destino_captura = tabuleiro[lf_cand][cf_cand]
                                                adversaria = False
                                                if jogador_atual == "P1":
                                                    if p_meio == "○" or p_meio == "D2":
                                                        adversaria = True
                                                else:
                                                    if p_meio == "◉" or p_meio == "D1":
                                                        adversaria = True
                                                if adversaria == True and p_destino_captura == "-":
                                                    continua = True
                                                    lf = ld
                                                    cf = cd

                # ---------- BLOCO 9 (A): MENSAGEM DE JOGADA RECUSADA ----------
                if sair_menu == False and mov_ok == False:
                    print("Jogada recusada! A vez continua com o jogador " + jogador_atual + ".")

                # ---------- BLOCO 10 (C): FIM DE JOGO E CONTAGEM (FOR ANINHADO) ----------
                if mov_ok == True:
                    if capturou == True:
                        sem_captura = 0
                    else:
                        sem_captura = sem_captura + 1

                    pecas1 = 0
                    pecas2 = 0
                    #for aninhado da contagem: o laco de fora (L) percorre as linhas e o de dentro (C) as colunas.
                    #Cada casa com "◉" ou "D1" soma em pecas1; cada casa com "○" ou "D2" soma em pecas2.
                    #Se um jogador chega a 0 pecas, o outro vence (testado logo abaixo).
                    for L in range(8):
                        for C in range(8):
                            if tabuleiro[L][C] == "◉" or tabuleiro[L][C] == "D1":
                                pecas1 = pecas1 + 1
                            elif tabuleiro[L][C] == "○" or tabuleiro[L][C] == "D2":
                                pecas2 = pecas2 + 1

                    #Fim de jogo: P2 sem pecas = vitoria do P1; P1 sem pecas = vitoria do P2; 1 peca para cada ou 20 jogadas sem captura = empate.
                    if pecas2 == 0:
                        vencedor = 1
                        partida_ativa = False
                    elif pecas1 == 0:
                        vencedor = 2
                        partida_ativa = False
                    elif (pecas1 == 1 and pecas2 == 1) or sem_captura >= 20:
                        vencedor = 0
                        partida_ativa = False

                    if partida_ativa == True:
                        if continua == False:
                            if jogador_atual == "P1":
                                jogador_atual = "P2"
                            else:
                                jogador_atual = "P1"
                            rodada = rodada + 1

            # ---------- BLOCO 11 (C): RESULTADO, PLACAR E SERIE ----------
            if jogar_novamente == True:
                partidas = partidas + 1

                if vencedor == 1:
                    print("Jogador 1 venceu!")
                    vit1 = vit1 + 1
                    seq1 = seq1 + 1
                    seq2 = 0
                    if seq1 > maior_seq1:
                        maior_seq1 = seq1
                    if serie > 0:
                        serie1 = serie1 + 1
                elif vencedor == 2:
                    print("Jogador 2 venceu!")
                    vit2 = vit2 + 1
                    seq2 = seq2 + 1
                    seq1 = 0
                    if seq2 > maior_seq2:
                        maior_seq2 = seq2
                    if serie > 0:
                        serie2 = serie2 + 1
                else:
                    print("A partida terminou empatada!")
                    empates = empates + 1
                    seq1 = 0
                    seq2 = 0

                print("Placar geral: J1 " + str(vit1) + " x " + str(vit2) + " J2 | Empates: " + str(empates))

                if serie > 0:
                    print("Serie: J1 " + str(serie1) + " x " + str(serie2) + " J2")
                    # Vitorias para ser campeao: 2 na melhor de 3 e 3 na melhor de 5 (serie // 2 + 1).
                    necessario = serie // 2 + 1
                    if serie1 >= necessario:
                        print("Jogador 1 e o campeao da melhor de " + str(serie) + "!")
                        jogar_novamente = False
                    elif serie2 >= necessario:
                        print("Jogador 2 e o campeao da melhor de " + str(serie) + "!")
                        jogar_novamente = False
                    else:
                        jogar_novamente = True
                else:
                    resposta_valida = False
                    while resposta_valida == False:
                        resposta = input("Jogar novamente? (1 - Sim / 2 - Nao): ")
                        if resposta == "1":
                            jogar_novamente = True
                            resposta_valida = True
                        elif resposta == "2":
                            jogar_novamente = False
                            resposta_valida = True
                        else:
                            print("Opcao invalida! Digite 1 ou 2.")

    elif entrada == "2":
        print("")
        print("===== REGRAS =====")
        print("- Dois jogadores no mesmo terminal; P1 embaixo e P2 em cima.")
        print("- Pedra anda 1 casa na diagonal para a frente.")
        print("- Dama anda 1 casa em qualquer diagonal.")
        print("- Vence quem eliminar todas as pecas do adversario.")
        print("- Empate com 1 peca para cada ou 20 jogadas sem captura.")
        print("- Modos de jogo: partida avulsa, melhor de 3 ou melhor de 5.")

    elif entrada == "3":
        print("")
        print("===== PLACAR E ESTATISTICAS =====")
        print("Partidas: " + str(partidas))
        print("Vitorias do Jogador 1: " + str(vit1))
        print("Vitorias do Jogador 2: " + str(vit2))
        print("Empates: " + str(empates))
        print("Maior sequencia do Jogador 1: " + str(maior_seq1))
        print("Maior sequencia do Jogador 2: " + str(maior_seq2))

        if partidas > 0:
            p10_1 = int(vit1 * 1000 / partidas)
            p10_2 = int(vit2 * 1000 / partidas)
            print("Percentual de vitorias do Jogador 1: " + str(p10_1 / 10) + "%")
            print("Percentual de vitorias do Jogador 2: " + str(p10_2 / 10) + "%")
        else:
            print("Percentuais: ainda nao ha partidas encerradas.")

    elif entrada == "4":
        print("Ate a proxima!")
        rodando = False
    else:
        print("Opcao invalida! Digite 1, 2, 3 ou 4.")
