# Casos de teste

Testes executados no `damas.py` (modo partida avulsa, salvo quando indicado). O resultado esperado foi definido antes de executar cada teste, com base nas regras do jogo e no enunciado. A coluna "Resultado obtido" registra o que de fato apareceu no terminal.

**Como ler as jogadas:** o jogo pergunta quatro coisas, uma de cada vez: coluna da origem (A a H), linha da origem (0 a 7), coluna do destino (A a H) e linha do destino (0 a 7). Neste documento, `A5` significa coluna A, linha 5, que na matriz e `tabuleiro[5][0]`. "A5 para B4" quer dizer: digitar `A`, `5`, `B` e `4`, cada um seguido de Enter.

Para repetir o teste do empate sem digitar as 20 jogadas, abra o Prompt de Comando na pasta do projeto e execute: `py damas.py < docs\entradas_empate.txt`.

| N | Entrada | Resultado esperado | Resultado obtido |
|---|---|---|---|
| 1 | No menu principal: `x`, Enter vazio e `9` | Cada entrada mostra "Opcao invalida! Digite 1, 2, 3 ou 4." e o menu volta, sem fechar o programa. | A mensagem apareceu 3 vezes e o menu voltou; `4` encerrou com "Ate a proxima!". |
| 2 | Jogar (`1`) e, na escolha do modo: `a`, Enter vazio e `9`; depois `1` | Cada entrada mostra "Opcao invalida! Digite 1, 2 ou 3." e pergunta o modo de novo; `1` inicia a partida avulsa. | A mensagem apareceu 3 vezes; depois `1` iniciou o jogo ("Rodada 1 - Vez do jogador P1."). |
| 3 | Coluna da origem: `z`, Enter vazio, `9` e `AB` | Cada entrada mostra "Coluna invalida! Digite de A a H." e a coluna e perguntada de novo, sem quebrar. | A mensagem apareceu 4 vezes e o programa continuou rodando. |
| 4 | Linha da origem: `8`, `-1`, `10`, `@` e `1.5` (coluna `A` valida; depois `5`, destino `B` e `4`) | Cada linha invalida mostra "Linha invalida! Digite um numero de 0 a 7." e a linha e perguntada de novo; ao final a jogada e aplicada. | A mensagem apareceu 5 vezes (uma por entrada invalida) e a jogada foi aplicada: "Movimento realizado." |
| 5 | Coluna do destino: `x`, Enter vazio e `1` (origem A5; depois destino `B` e `4`) | Cada entrada mostra "Coluna invalida! Digite de A a H." e a coluna do destino e pedida de novo; ao final a jogada e aplicada. | A mensagem apareceu 3 vezes e a jogada foi aplicada: "Movimento realizado." |
| 6 | Linha do destino: `9` e `x` (origem A5, destino coluna `B`; depois `4`) | Cada entrada mostra "Linha invalida! Digite um numero de 0 a 7." e a linha do destino e pedida de novo; ao final a jogada e aplicada. | A mensagem apareceu 2 vezes e a jogada foi aplicada: "Movimento realizado." |
| 7 | Casa ocupada: mover a peca de B6 para A5, onde ja ha peca propria | Mostra "Destino invalido: escolha uma casa escura vazia." e "Jogada recusada!"; o tabuleiro nao muda e a vez continua com P1. | As duas mensagens apareceram e a vez continuou com o jogador P1. |
| 8 | Origem em casa vazia: A3 para B4 | Mostra "Origem invalida: escolha uma peca do jogador da vez." e "Jogada recusada!". | As duas mensagens apareceram e a vez continuou com P1. |
| 9 | Peca do outro jogador: P1 tenta mover a peca de P2 em B2 para A3 | Mostra "Origem invalida: escolha uma peca do jogador da vez." e "Jogada recusada!". | As duas mensagens apareceram e a vez continuou com P1. |
| 10 | Destino em casa clara: A5 para A4 | Mostra "Destino invalido: escolha uma casa escura vazia." e "Jogada recusada!". | As duas mensagens apareceram e a vez continuou com P1. |
| 11 | Pedra andando duas casas: A5 para C3 | Mostra "Movimento invalido: pedras avancam uma casa na diagonal." e "Jogada recusada!". | As duas mensagens apareceram; o tabuleiro nao mudou e a vez continuou com P1. |
| 12 | Pedra andando para tras: P1 joga A5 para B4; P2 joga B2 para A3; P1 tenta voltar de B4 para A5 | As duas primeiras jogadas sao aplicadas; a terceira mostra "Movimento invalido: pedras avancam uma casa na diagonal." e "Jogada recusada!". | "Movimento realizado." apareceu 2 vezes; a volta foi recusada e a vez continuou com P1. |
| 13 | Jogada valida: P1 joga A5 para B4 | Mostra "Movimento realizado.", a peca aparece em B4 no tabuleiro e a vez passa para P2 (Rodada 2). | A peca andou, o tabuleiro foi redesenhado e apareceu "Rodada 2 - Vez do jogador P2." |
| 14 | Letras maiusculas e minusculas: P1 joga `A`,`5` para `B`,`4`; P2 joga `b`,`2` para `A`,`3` | As duas formas de digitar a coluna sao aceitas e as duas jogadas sao aplicadas. | "Movimento realizado." apareceu 2 vezes. |
| 15 | Digitar `menu` na coluna da origem durante a partida | A partida e encerrada e o programa volta ao menu principal. | O menu principal foi exibido de novo. |
| 16 | Partida avulsa com 20 jogadas validas seguidas, sem captura (arquivo `docs/entradas_empate.txt`); depois `2` em "Jogar novamente?" | A partida termina empatada (20 jogadas sem captura), mostra o placar com 1 empate e pergunta se quer jogar novamente. | Apareceu "A partida terminou empatada!", "Placar geral: J1 0 x 0 J2 / Empates: 1" e a pergunta; com `2` voltou ao menu. |
| 17 | Apos o empate, `1` em "Jogar novamente?"; depois `menu` e a opcao `3` (placar) | O tabuleiro volta a posicao inicial (reinicio) e o placar e mantido (1 partida, 1 empate). | Apareceu "Rodada 1 - Vez do jogador P1." com o tabuleiro inicial; o placar mostrou Partidas: 1 e Empates: 1. |
| 18 | Opcoes `2` (regras) e `3` (placar) no menu, sem partidas jogadas | `2` mostra as regras; `3` mostra o placar zerado e avisa que ainda nao ha partidas para o percentual. | As regras foram exibidas e o placar mostrou "Percentuais: ainda nao ha partidas encerradas." |

Observacao: a casa clara nunca recebe peca; a linha 0 fica no topo do tabuleiro e a coluna A a esquerda.

## Casos pendentes (dependem da captura, ainda nao implementada)

Enquanto nao houver captura, nenhum jogador elimina pecas do adversario; por isso os casos abaixo serao executados e registrados depois que o bloco de regras for concluido:

- partida normal ate a vitoria por eliminacao (e, em seguida, a vitoria no placar e nas estatisticas);
- captura simples e captura obrigatoria (so jogadas de captura valem quando ha captura);
- captura multipla (a mesma peca continua capturando) e promocao a dama;
- melhor de 3 e melhor de 5 chegando ao campeao da serie.
