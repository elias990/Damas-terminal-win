# ============================================================
# DAMAS NO TERMINAL - UNINASSAU - Disciplina: Coding (2a Avaliacao)
# Integrantes:
#   A - Alvaro Sollon Teixeira Araujo  -> Base (matriz, exibicao, reinicio, menu, leitura validada)
#   B - Elias Gustavo da Silva Pereira -> Regras (movimento, captura, promocao)
#   C - Argemiro Menescal Lima Neto    -> Fim de jogo, placar, melhor de N, estatisticas
# ============================================================

# ---------- BLOCO 1 (A): MATRIZ DO TABULEIRO ----------
# A matriz tabuleiro e uma lista de 8 listas (as linhas), e cada linha tem 8 textos (as colunas).
# tabuleiro[i][j] acessa a casa da linha i e da coluna j (i e j vao de 0 a 7).
# Legenda: "P1"/"P2" = pedra do jogador 1/2; "D1"/"D2" = dama; "--" = casa escura vazia; "  " = casa clara (nunca usada).
tabuleiro = [
    ["  ", "P2", "  ", "P2", "  ", "P2", "  ", "P2"],
    ["P2", "  ", "P2", "  ", "P2", "  ", "P2", "  "],
    ["  ", "P2", "  ", "P2", "  ", "P2", "  ", "P2"],
    ["--", "  ", "--", "  ", "--", "  ", "--", "  "],
    ["  ", "--", "  ", "--", "  ", "--", "  ", "--"],
    ["P1", "  ", "P1", "  ", "P1", "  ", "P1", "  "],
    ["  ", "P1", "  ", "P1", "  ", "P1", "  ", "P1"],
    ["P1", "  ", "P1", "  ", "P1", "  ", "P1", "  "]
]

# ---------- BLOCO 2 (B): VARIAVEIS DAS REGRAS ----------
mov_ok = False        # indica se a jogada foi validada e aplicada
capturou = False      # indica se houve captura na jogada atual
continua = False      # indica se a mesma peca deve continuar capturando

# ---------- BLOCO 2 (C): VARIAVEIS DE PLACAR, SERIE E CONTROLE ----------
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
vencedor = 0          # 0 = empate/sem vencedor, 1 = J1, 2 = J2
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
            print("3 - Melhor de 3")
            print("5 - Melhor de 5")
            entrada_modo = input("Escolha o modo: ")
            if entrada_modo == "1":
                serie = 0
                modo_valido = True
            elif entrada_modo == "3":
                serie = 3
                modo_valido = True
            elif entrada_modo == "5":
                serie = 5
                modo_valido = True
            else:
                print("Opcao invalida! Digite 1, 3 ou 5.")

        serie1 = 0
        serie2 = 0
        jogar_novamente = True

        while jogar_novamente == True:
            # ---------- BLOCO 4 (A): REINICIO DO TABULEIRO ----------
            # for aninhado do reinicio: o laco de fora (i) percorre as 8 linhas e o de dentro (j) percorre as 8 colunas,
            # visitando as 64 casas, de tabuleiro[0][0] ate tabuleiro[7][7].
            # Em cada casa: (i + j) % 2 == 0 e casa clara (fica em branco); nas casas escuras, as linhas 0 a 2
            # recebem "P2", as linhas 5 a 7 recebem "P1" e as linhas 3 e 4 ficam vazias ("--").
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

            # ---------- BLOCO 5 (C): INICIALIZACAO DA PARTIDA ----------
            jogador_atual = "P1"
            partida_ativa = True
            vencedor = 0
            pecas1 = 12
            pecas2 = 12
            sem_captura = 0
            rodada = 1

            while partida_ativa == True:
                # ---------- BLOCO 6 (A): EXIBICAO DO TABULEIRO ----------
                # Cabecalho: um for monta o texto com os numeros das colunas (0 a 7) para o jogador se orientar.
                cabecalho = "     "
                for j in range(8):
                    cabecalho = cabecalho + str(j) + "    "
                print("")
                print(cabecalho)
                # for aninhado da exibicao: o laco de fora (i) percorre as linhas; para cada linha, o laco de dentro (j)
                # percorre as colunas e acrescenta o conteudo de tabuleiro[i][j] ao texto da linha (linha_txt).
                # Ao fim das 8 colunas, a linha pronta e impressa com o numero da linha na frente.
                for i in range(8):
                    linha_txt = str(i) + "  |"
                    for j in range(8):
                        linha_txt = linha_txt + " " + tabuleiro[i][j] + " |"
                    print(linha_txt)
                print("")
                print("Rodada " + str(rodada) + " - Vez do jogador " + jogador_atual + ".")

                # ---------- BLOCO 7 (A): LEITURA E VALIDACAO DAS 4 COORDENADAS ----------
                sair_menu = False
                # Coordenadas de origem e destino: -1 significa que ainda nao foram lidas.
                lo = -1
                co = -1
                ld = -1
                cd = -1

                # Leitura da Linha de Origem
                # valida e uma flag (True/False): o while repete a pergunta ate a entrada ser valida.
                valida = False
                while valida == False:
                    entrada_coord = input("Linha da origem (0 a 7, ou 'menu' para voltar): ")
                    if entrada_coord == "menu":
                        valida = True
                        sair_menu = True
                    else:
                        # O texto digitado so e aceito se for IGUAL a "0", "1", ..., "7" (str(n)). Letra, simbolo, campo vazio
                        # e numero fora de 0 a 7 nunca coincidem; entao o programa avisa e pergunta de novo, sem try/except.
                        for n in range(8):
                            if entrada_coord == str(n):
                                valida = True
                                lo = n
                        if valida == False:
                            print("Entrada invalida! Digite um numero de 0 a 7 ou 'menu'.")

                if sair_menu == False:
                    # Leitura da Coluna de Origem
                    valida = False
                    while valida == False:
                        entrada_coord = input("Coluna da origem (0 a 7): ")
                        # Mesma validacao: compara o texto digitado com "0" a "7" (str(n)).
                        for n in range(8):
                            if entrada_coord == str(n):
                                valida = True
                                co = n
                        if valida == False:
                            print("Entrada invalida! Digite um numero de 0 a 7.")

                    # Leitura da Linha de Destino
                    valida = False
                    while valida == False:
                        entrada_coord = input("Linha do destino (0 a 7): ")
                        # Mesma validacao: compara o texto digitado com "0" a "7" (str(n)).
                        for n in range(8):
                            if entrada_coord == str(n):
                                valida = True
                                ld = n
                        if valida == False:
                            print("Entrada invalida! Digite um numero de 0 a 7.")

                    # Leitura da Coluna de Destino
                    valida = False
                    while valida == False:
                        entrada_coord = input("Coluna do destino (0 a 7): ")
                        # Mesma validacao: compara o texto digitado com "0" a "7" (str(n)).
                        for n in range(8):
                            if entrada_coord == str(n):
                                valida = True
                                cd = n
                        if valida == False:
                            print("Entrada invalida! Digite um numero de 0 a 7.")

                if sair_menu == True:
                    partida_ativa = False
                    jogar_novamente = False

                # ---------- BLOCO 8 (B): REGRAS, MOVIMENTO, CAPTURA E PROMOCAO ----------
                mov_ok = False
                capturou = False
                continua = False

                if sair_menu == False:
                    p_orig = tabuleiro[lo][co]
                    p_dest = tabuleiro[ld][cd]

                    origem_ok = False
                    if jogador_atual == "P1":
                        if p_orig == "P1" or p_orig == "D1":
                            origem_ok = True
                    else:
                        if p_orig == "P2" or p_orig == "D2":
                            origem_ok = True

                    if origem_ok == False:
                        print("Origem invalida: escolha uma peca do jogador da vez.")
                    elif (ld + cd) % 2 != 1 or p_dest != "--":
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

                        if p_orig == "P1" or p_orig == "P2":
                            if jogador_atual == "P1":
                                direcao = -1
                            else:
                                direcao = 1

                            if dl == direcao and adc == 1:
                                mov_ok = True
                        else:
                            if adl == 1 and adc == 1:
                                mov_ok = True

                        if mov_ok == False:
                            print("Movimento invalido: pedras avancam uma casa na diagonal; damas movem uma casa em qualquer diagonal.")
                        else:
                            tabuleiro[ld][cd] = p_orig
                            tabuleiro[lo][co] = "--"
                            print("Movimento realizado.")

                # ---------- BLOCO 9 (A): MENSAGEM GERAL DE JOGADA RECUSADA ----------
                if sair_menu == False and mov_ok == False:
                    print("Jogada recusada! A vez continua com o jogador " + jogador_atual + ".")

                # ---------- BLOCO 10 (C): FIM DE JOGO, CONTAGEM E TROCA DA VEZ ----------
                if mov_ok == True:
                    if capturou == True:
                        sem_captura = 0
                    else:
                        sem_captura = sem_captura + 1

                    # Conta as pecas usando for aninhado
                    pecas1 = 0
                    pecas2 = 0
                    # for aninhado da contagem: o laco de fora (i) percorre as linhas e o de dentro (j) as colunas.
                    # Cada casa com "P1" ou "D1" soma em pecas1; cada casa com "P2" ou "D2" soma em pecas2.
                    # Se um jogador chega a 0 pecas, o outro vence (testado logo abaixo).
                    for i in range(8):
                        for j in range(8):
                            if tabuleiro[i][j] == "P1" or tabuleiro[i][j] == "D1":
                                pecas1 = pecas1 + 1
                            elif tabuleiro[i][j] == "P2" or tabuleiro[i][j] == "D2":
                                pecas2 = pecas2 + 1

                    # Vitoria por eliminacao
                    if pecas2 == 0:
                        vencedor = 1
                        partida_ativa = False
                    elif pecas1 == 0:
                        vencedor = 2
                        partida_ativa = False
                    # Empate: uma peca para cada jogador ou 20 jogadas sem captura
                    elif (pecas1 == 1 and pecas2 == 1) or sem_captura >= 20:
                        vencedor = 0
                        partida_ativa = False

                    # So troca a vez se a partida continuar ativa e nao houver captura multipla
                    if partida_ativa == True:
                        if continua == False:
                            if jogador_atual == "P1":
                                jogador_atual = "P2"
                            else:
                                jogador_atual = "P1"
                            rodada = rodada + 1

            # ---------- BLOCO 11 (C): RESULTADO, PLACAR, SERIE E REINICIO ----------
            if jogar_novamente == True:
                partidas = partidas + 1

                if vencedor == 1:
                    print("Jogador 1 venceu por eliminacao!")
                    vit1 = vit1 + 1
                    seq1 = seq1 + 1
                    seq2 = 0
                    if seq1 > maior_seq1:
                        maior_seq1 = seq1
                    if serie > 0:
                        serie1 = serie1 + 1
                elif vencedor == 2:
                    print("Jogador 2 venceu por eliminacao!")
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
        # ---------- BLOCO C: REGRAS ----------
        print("")
        print("===== REGRAS =====")
        print("- Dois jogadores usam o mesmo terminal.")
        print("- P1 comeca embaixo e avanca para linhas menores.")
        print("- P2 comeca em cima e avanca para linhas maiores.")
        print("- Pedras andam uma casa na diagonal para a frente.")
        print("- Damas andam uma casa em qualquer diagonal.")
        print("- Vence quem eliminar todas as pecas do adversario.")
        print("- Ha empate com uma peca para cada jogador ou 20 jogadas sem captura.")
        print("- Modos: partida avulsa, melhor de 3 e melhor de 5.")

    elif entrada == "3":
        # ---------- BLOCO C: PLACAR E ESTATISTICAS ----------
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
