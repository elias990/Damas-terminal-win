# Casos de teste

Testes executados no `damas.py` (modo partida avulsa, salvo quando indicado). O resultado esperado foi definido antes de executar cada teste, com base nas regras do jogo e no enunciado. A coluna "Resultado obtido" registra o que de fato apareceu no terminal.

Para repetir o teste do empate sem digitar as 20 jogadas, abra o Prompt de Comando na pasta do projeto e execute: `py damas.py < docs\entradas_empate.txt`.

| N | Entrada | Resultado esperado | Resultado obtido |
|---|---|---|---|
| 1 | No menu principal: `x`, Enter vazio e `9` | Cada entrada mostra "Opcao invalida! Digite 1, 2, 3 ou 4." e o menu volta, sem fechar o programa. | A mensagem apareceu 3 vezes e o menu voltou todas as vezes; `4` encerrou com "Ate a proxima!". |
| 2 | Jogar (`1`) e, na escolha do modo: `a`, Enter vazio e `2` | Cada entrada mostra "Opcao invalida! Digite 1, 3 ou 5." e pergunta o modo de novo. | A mensagem apareceu 3 vezes; depois `1` (partida avulsa) iniciou o jogo. |
| 3 | Linha da origem: letra `a` | Mostra "Entrada invalida! Digite um numero de 0 a 7 ou 'menu'." e pergunta a linha de novo, sem quebrar. | A mensagem apareceu e a linha da origem foi perguntada de novo. |
| 4 | Linha da origem: Enter vazio (nada digitado) | Mostra "Entrada invalida! Digite um numero de 0 a 7 ou 'menu'." e pergunta de novo. | A mensagem apareceu e a linha da origem foi perguntada de novo. |
| 5 | Linha da origem: `8`, `-1`, `10`, `@` e `1.5` (fora do intervalo 0 a 7 ou sem ser um digito) | Cada entrada mostra "Entrada invalida! Digite um numero de 0 a 7 ou 'menu'." e pergunta de novo. | A mensagem apareceu 5 vezes, uma para cada entrada, e o programa continuou rodando. |
| 6 | Jogada com 3 entradas invalidas: coluna da origem `x`, linha do destino vazia e coluna do destino `9` (as demais corretas: origem 5,0 e destino 4,1) | Cada coordenada invalida mostra "Entrada invalida! Digite um numero de 0 a 7." e e pedida de novo; depois a jogada e aplicada. | A mensagem apareceu 3 vezes (uma por coordenada invalida) e a jogada foi aplicada: "Movimento realizado." |
| 7 | Casa ocupada: mover a peca de (6,1) para (5,0), onde ja ha peca propria | Mostra "Destino invalido: escolha uma casa escura vazia." e "Jogada recusada!"; o tabuleiro nao muda e a vez continua com P1. | As duas mensagens apareceram e a vez continuou com o jogador P1. |
| 8 | Origem em casa vazia: (3,0) para (4,1) | Mostra "Origem invalida: escolha uma peca do jogador da vez." e "Jogada recusada!". | As duas mensagens apareceram e a vez continuou com P1. |
| 9 | Peca do outro jogador: P1 tenta mover a peca de P2 em (2,1) para (3,0) | Mostra "Origem invalida: escolha uma peca do jogador da vez." e "Jogada recusada!". | As duas mensagens apareceram e a vez continuou com P1. |
| 10 | Destino em casa clara: (5,0) para (4,0) | Mostra "Destino invalido: escolha uma casa escura vazia." e "Jogada recusada!". | As duas mensagens apareceram e a vez continuou com P1. |
| 11 | Pedra andando duas casas: (5,0) para (3,2) | Mostra "Movimento invalido: ..." e "Jogada recusada!". | As duas mensagens apareceram; o tabuleiro nao mudou e a vez continuou com P1. |
| 12 | Pedra andando para tras: P1 joga (5,0) para (4,1); P2 joga (2,1) para (3,0); P1 tenta voltar de (4,1) para (5,0) | As duas primeiras jogadas sao aplicadas; a terceira mostra "Movimento invalido: ..." e "Jogada recusada!". | "Movimento realizado." apareceu 2 vezes; a volta foi recusada e a vez continuou com P1. |
| 13 | Jogada valida: P1 joga (5,0) para (4,1) | Mostra "Movimento realizado.", a peca aparece em (4,1) no tabuleiro e a vez passa para P2 (Rodada 2). | A peca andou, o tabuleiro foi redesenhado e apareceu "Rodada 2 - Vez do jogador P2." |
| 14 | Digitar `menu` na linha da origem durante a partida | A partida e encerrada e o programa volta ao menu principal. | O menu principal foi exibido de novo. |
| 15 | Partida avulsa com 20 jogadas validas seguidas, sem captura (arquivo `docs/entradas_empate.txt`); depois `2` em "Jogar novamente?" | A partida termina empatada (20 jogadas sem captura), mostra o placar com 1 empate e pergunta se quer jogar novamente. | Apareceu "A partida terminou empatada!", "Placar geral: J1 0 x 0 J2 / Empates: 1" e a pergunta; com `2` voltou ao menu. |
| 16 | Apos o empate, `1` em "Jogar novamente?"; depois `menu` e a opcao `3` (placar) | O tabuleiro volta a posicao inicial (reinicio) e o placar e mantido (1 partida, 1 empate). | Apareceu "Rodada 1 - Vez do jogador P1." com o tabuleiro inicial; o placar mostrou Partidas: 1 e Empates: 1. |
| 17 | Opcoes `2` (regras) e `3` (placar) no menu, sem partidas jogadas | `2` mostra as regras; `3` mostra o placar zerado e avisa que ainda nao ha partidas para o percentual. | As regras foram exibidas e o placar mostrou "Percentuais: ainda nao ha partidas encerradas." |

Observacao: a casa clara nunca recebe peca e os indices de linha e coluna vao de 0 a 7; a linha 0 fica no topo do tabuleiro e a coluna 0 a esquerda.

## Casos pendentes (dependem da captura, ainda nao implementada)

Enquanto nao houver captura, nenhum jogador elimina pecas do adversario; por isso os casos abaixo serao executados e registrados depois que o bloco de regras for concluido:

- partida normal ate a vitoria por eliminacao (e, em seguida, a vitoria no placar e nas estatisticas);
- captura simples e captura obrigatoria (so jogadas de captura valem quando ha captura);
- captura multipla (a mesma peca continua capturando) e promocao a dama;
- melhor de 3 e melhor de 5 chegando ao campeao da serie.
