# Damas no terminal — versão 3

Este README resume as alterações e os acréscimos presentes em `damasv3.py`, comparando-o com o primeiro arquivo enviado. Na primeira versão, o programa montava e reiniciava o tabuleiro, exibia-o uma vez ao iniciar uma partida e ainda deixava regras e placar como “em construção”.

## Partida e movimentos

- **Modos de jogo:** ao escolher jogar, é possível iniciar uma partida avulsa, uma série melhor de 3 ou uma série melhor de 5.
- **Reinício:** cada nova partida da série restaura a disposição inicial do tabuleiro e começa com o jogador P1.
- **Exibição e entrada:** o tabuleiro é mostrado a cada turno. O programa solicita linha e coluna da origem e do destino, com coordenadas de `0` a `7`.
- **Validação:** rejeita coordenadas fora do tabuleiro ou que não sejam números inteiros, uma origem sem peça do jogador da vez e destinos que não sejam casas escuras vazias (`--`).
- **Movimento das pedras:** P1 avança uma casa na diagonal em direção às linhas menores; P2 avança uma casa na diagonal em direção às linhas maiores.
- **Movimento das damas:** peças `D1` e `D2`, caso existam no tabuleiro, podem mover uma casa na diagonal para frente ou para trás.
- **Turnos e rodada:** depois de um movimento válido, o programa atualiza o tabuleiro, conta a jogada e passa a vez ao outro jogador se a partida continuar. Tentativas inválidas não mudam a posição nem a vez.
- **Saída da partida:** digitar `menu` no pedido da linha de origem encerra a partida atual e retorna ao menu principal.

## Fim de jogo e séries

- O programa conta as peças de cada jogador percorrendo o tabuleiro e verifica se um dos lados ficou sem peças.
- Também encerra a partida como empate quando resta uma peça para cada jogador ou quando chegam a 20 jogadas válidas sem captura.
- Na partida avulsa, após o resultado, é possível escolher se deseja jogar novamente.
- Nas séries melhor de 3 e melhor de 5, o primeiro jogador que alcançar, respectivamente, 2 ou 3 vitórias vence a série. Empates não contam como vitória e a próxima partida começa automaticamente.

## Placar e estatísticas

O menu agora apresenta partidas encerradas, vitórias de cada jogador, empates, maior sequência de vitórias e percentual de vitórias. Os dados ficam em memória durante a execução do programa; não são gravados em arquivo e voltam ao início quando o programa é fechado.

## Menu de regras

A opção de regras informa quem começa, a direção de avanço das pedras, o movimento simples das damas, os critérios de resultado e os modos disponíveis. O menu principal mantém as opções para jogar, ver regras, consultar estatísticas e sair.

## Limitações desta versão

O próprio arquivo indica que captura, captura múltipla e promoção ainda dependem da integração final do Bloco B. Assim, pedras não são removidas, não há captura obrigatória e nenhuma pedra é promovida a dama. Embora o movimento de `D1` e `D2` esteja previsto, o tabuleiro inicial não contém damas e esta versão não cria uma por promoção.

Como não há captura implementada, cada movimento válido incrementa o contador de jogadas sem captura. Por isso, o empate por 20 jogadas sem captura pode ocorrer; o fim por eliminação está programado, mas não é alcançado por capturas nesta versão.

## Como executar

Com Python 3 instalado, abra o terminal na pasta do arquivo e execute:

```bash
python damasv3.py
```

Escolha uma opção no menu. Para jogar, informe cada coordenada separadamente como um número entre `0` e `7`; digite `menu` quando for solicitada a linha da origem para voltar ao menu.
