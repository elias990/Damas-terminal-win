# Casos de teste

Testes executados no `damas.py` (modo partida avulsa, salvo quando indicado). O resultado esperado foi definido antes de executar cada teste, com base nas regras do jogo e no enunciado. A coluna "Resultado obtido" registra o que de fato apareceu no terminal.

**Como ler as jogadas:** o jogo pergunta quatro coisas, uma de cada vez: coluna da origem (A a H), linha da origem (0 a 7), coluna do destino (A a H) e linha do destino (0 a 7). Neste documento, `A5` significa coluna A, linha 5, que na matriz e `tabuleiro[5][0]`. "A5 para B4" quer dizer: digitar `A`, `5`, `B` e `4`, cada um seguido de Enter.

Para repetir os testes longos sem digitar as jogadas, abra o Prompt de Comando na pasta do projeto e execute: `py damas.py < docs\entradas_empate.txt` (empate), `py damas.py < docs\entradas_vitoria.txt` (vitoria do jogador 1) ou `py damas.py < docs\entradas_serie.txt` (melhor de 3).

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
| 11 | Pedra andando duas casas: A5 para C3 | Mostra "Captura invalida: salte uma peca adversaria para uma casa vazia." (o salto de 2 casas so vale sobre peca do adversario) e "Jogada recusada!". | As duas mensagens apareceram; o tabuleiro nao mudou e a vez continuou com P1. |
| 12 | Pedra andando para tras: P1 joga A5 para B4; P2 joga B2 para A3; P1 tenta voltar de B4 para A5 | As duas primeiras jogadas sao aplicadas; a terceira mostra "Movimento invalido: pedras avancam uma casa na diagonal." e "Jogada recusada!". | "Movimento realizado." apareceu 2 vezes; a volta foi recusada e a vez continuou com P1. |
| 13 | Jogada valida: P1 joga A5 para B4 | Mostra "Movimento realizado.", a peca aparece em B4 no tabuleiro e a vez passa para P2 (Rodada 2). | A peca andou, o tabuleiro foi redesenhado e apareceu "Rodada 2 - Vez do jogador P2." |
| 14 | Letras maiusculas e minusculas: P1 joga `A`,`5` para `B`,`4`; P2 joga `b`,`2` para `A`,`3` | As duas formas de digitar a coluna sao aceitas e as duas jogadas sao aplicadas. | "Movimento realizado." apareceu 2 vezes. |
| 15 | Digitar `menu` na coluna da origem durante a partida | A partida e encerrada e o programa volta ao menu principal. | O menu principal foi exibido de novo. |
| 16 | Partida avulsa com 20 jogadas validas seguidas, sem captura (arquivo `docs/entradas_empate.txt`); depois `2` em "Jogar novamente?" | A partida termina empatada (20 jogadas sem captura), mostra o placar com 1 empate e pergunta se quer jogar novamente. | Apareceu "A partida terminou empatada!", "Placar geral: J1 0 x 0 J2 / Empates: 1" e a pergunta; com `2` voltou ao menu. |
| 17 | Apos o empate, `1` em "Jogar novamente?"; depois `menu` e a opcao `3` (placar) | O tabuleiro volta a posicao inicial (reinicio) e o placar e mantido (1 partida, 1 empate). | Apareceu "Rodada 1 - Vez do jogador P1." com o tabuleiro inicial; o placar mostrou Partidas: 1 e Empates: 1. |
| 18 | Captura obrigatoria: P1 joga C5 para D4; P2 joga B2 para C3 (colocando uma peca ao alcance); P1 tenta um movimento simples A5 para B4 em vez de capturar; depois captura com D4 para B2 | O movimento simples e recusado com "Captura obrigatoria: escolha uma jogada que capture uma peca adversaria." e "Jogada recusada!"; a captura D4 para B2 e aceita e a peca de P2 em C3 e removida. | A recusa apareceu uma vez, a vez continuou com P1 e a captura foi aceita ("Movimento realizado."). |
| 19 | Captura multipla: P1 joga A5 para B4; P2 joga B2 para A3; P1 joga C5 para D4; P2 captura de A3 para C5 e a mesma peca ainda pode capturar | Depois da primeira captura de P2 a vez NAO passa para P1: o jogo mostra o tabuleiro de novo, ainda na rodada 4 e com a vez do jogador P2. | O jogo mostrou de novo "Rodada 4 - Vez do jogador P2." (2 vezes no total) e a peca capturada saiu do tabuleiro. |
| 20 | Durante a captura multipla, P2 tenta mover outra peca (H2 para G3) em vez de continuar com a peca que capturou | Mostra "Captura multipla obrigatoria: continue com a mesma peca." e "Jogada recusada!"; a vez continua com P2. | As duas mensagens apareceram e a vez continuou com o jogador P2. |
| 21 | Promocao: sequencia de 8 jogadas em que uma pedra de P1 chega a linha 0 (arquivo de entradas gerado para o teste) | Quando a pedra de P1 chega a linha 0, mostra "Peca promovida a dama!" e a casa passa a mostrar D1. | "Peca promovida a dama!" apareceu uma vez e o tabuleiro passou a mostrar D1 na linha 0. |
| 22 | Partida avulsa completa ate a vitoria do jogador 1 (arquivo `docs/entradas_vitoria.txt`); depois `2` em "Jogar novamente?" e a opcao `3` (placar) | P2 fica sem pecas, aparece "Jogador 1 venceu!", o placar mostra J1 1 x 0 J2 e o percentual do jogador 1 e 100.0%. | Apareceu "Jogador 1 venceu!", "Placar geral: J1 1 x 0 J2 / Empates: 0" e, no placar, "Percentual de vitorias do Jogador 1: 100.0%". |
| 23 | Melhor de 3 (modo `2`): duas partidas seguidas vencidas pelo jogador 1 (arquivo `docs/entradas_serie.txt`); depois a opcao `3` (placar) | Depois da 1a vitoria mostra "Serie: J1 1 x 0 J2" e a 2a partida comeca sozinha; depois da 2a vitoria aparece "Jogador 1 e o campeao da melhor de 3!" e as estatisticas mostram maior sequencia 2. | A serie terminou em J1 2 x 0 J2 com o campeao anunciado e "Maior sequencia do Jogador 1: 2" no placar. |
| 24 | Opcoes `2` (regras) e `3` (placar) no menu, sem partidas jogadas | `2` mostra as regras; `3` mostra o placar zerado e avisa que ainda nao ha partidas para o percentual. | As regras foram exibidas e o placar mostrou "Percentuais: ainda nao ha partidas encerradas." |

Observacao: a casa clara nunca recebe peca; a linha 0 fica no topo do tabuleiro e a coluna A a esquerda. As capturas valem nas 4 diagonais (para pedras e damas), a captura e obrigatoria e, depois de capturar, a mesma peca continua se puder capturar de novo.

## Limitacao conhecida

Se um jogador ficar com pecas mas sem nenhum movimento possivel (todas bloqueadas), o jogo nao encerra a partida sozinho: o jogador pode digitar `menu` na coluna da origem para sair. Este caso nao esta entre as regras implementadas.


## Bloco B — regras, capturas e promocao

| Caso | Posicao ou jogada | Resultado obtido |
|---|---|---|
| Captura simples e obrigatoria | P1 move A5 para B4; P2 move D2 para C3; P1 tenta uma jogada simples e depois captura de B4 para D2. | A jogada simples foi recusada; a captura foi aceita, removeu C3 e a vez passou a P2 quando nao havia outra captura. |
| Captura para tras por pedra | Tabuleiro controlado: P1 em D4, P2 em C5; P1 joga D4 para B6. | A captura na diagonal para tras foi aceita e a peca adversaria removida. |
| Captura multipla e promocao | Tabuleiro controlado: P1 em B4 e C5; P2 em C3 e E1; D2 e F0 vazias. P1 captura de B4 para D2 e depois de D2 para F0. | A troca de origem durante a sequencia foi recusada; a mesma peca capturou novamente, chegou a F0, virou D1 e encerrou a sequencia. |
| Movimento curto da dama | Tabuleiro controlado: D1 em D4; dama move para C5. | Movimento diagonal para tras de uma casa aceito. |
| Limite do tabuleiro | Tabuleiro controlado: P1 em A1 e P2 em B0; a varredura avalia a diagonal cujo destino seria fora do tabuleiro. | O indice negativo foi descartado antes de consultar a matriz; nao houve captura falsa nem erro. |
| Sem captura | Arquivo `docs/entradas_empate.txt`, com as quebras de linha convertidas para LF no teste neste ambiente. | 20 jogadas sem captura terminaram em empate, sem rejeicoes. |

### Teste de mesa do `for` aninhado

Cenario controlado: todas as casas escuras estao vazias, com P1 em `(4,1)` e P2 em `(3,2)`. Os lacos de `i` e `j` percorrem as 64 casas; quando chegam a `(4,1)`, os lacos `a` e `b` testam as quatro diagonais:

| `a` | `b` | `di` | `dj` | Casa intermediaria | Destino | Decisao |
|---:|---:|---:|---:|---|---|---|
| 0 | 0 | -1 | -1 | `(3,0)` vazia | `(2,-1)` fora do tabuleiro | Ignora sem consultar indice invalido. |
| 0 | 1 | -1 | 1 | `(3,2)` ocupada por P2 | `(2,3)` vazia | Marca `deve_capturar = True`. |
| 1 | 0 | 1 | -1 | `(5,0)` vazia | `(6,-1)` fora do tabuleiro | Ignora sem consultar indice invalido. |
| 1 | 1 | 1 | 1 | `(5,2)` vazia | `(6,3)` vazia | Mantem `deve_capturar = True`. |

Os casos 18 a 23 da tabela principal, acima, exercitam as mesmas regras pelo teclado, sem alterar o tabuleiro: captura obrigatoria, captura multipla, troca de peca durante a sequencia, promocao, vitoria e serie.
