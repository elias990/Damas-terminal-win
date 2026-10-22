# Damas no terminal

Este README descreve as modificações feitas em `damas.py` em relação ao arquivo da primeira versão.

## O que mudou

Na primeira versão, a opção **Jogar** reiniciava e exibia o tabuleiro uma vez e, em seguida, mostrava a mensagem “partida ainda não implementada”. A partida agora continua em um laço que exibe o tabuleiro a cada jogada e solicita a origem e o destino da peça.

Foram acrescentadas estas regras e validações:

- **Turno inicial:** cada nova partida começa com o jogador P1.
- **Coordenadas:** as quatro coordenadas devem ser números inteiros entre 0 e 7. Entradas que não sejam números inteiros também são rejeitadas.
- **Origem:** a casa de origem deve conter uma pedra ou dama pertencente ao jogador da vez.
- **Destino:** deve ser uma casa escura vazia (`--`).
- **Pedras:** P1 move uma casa na diagonal em direção às linhas menores; P2 move uma casa na diagonal em direção às linhas maiores.
- **Damas:** uma dama (`D1` ou `D2`) move uma casa na diagonal em qualquer direção.
- **Conclusão do movimento:** em uma jogada válida, a peça é transferida para o destino, a origem fica vazia e a vez passa ao outro jogador. Uma tentativa inválida não altera o tabuleiro nem troca a vez.
- **Voltar ao menu:** digite `menu` quando for solicitada a linha de origem.

## Como executar

No terminal, dentro da pasta que contém `damas.py`, execute:

```bash
python damas.py
```

Escolha `1 - Jogar`. Para cada jogada, informe linha e coluna da origem e, depois, linha e coluna do destino, usando índices de `0` a `7`.

## O que continua fora do escopo

Esta alteração cobre somente validação e movimentos simples do Bloco B. Não foram implementados captura, captura obrigatória, captura múltipla, promoção de pedra para dama, detecção de fim de jogo nem placar. As opções de regras e placar do menu continuam como estavam na primeira versão.

## Verificações realizadas

Foi verificada a sintaxe do arquivo e foram feitas execuções com entradas simuladas para conferir movimentos de pedras, alternância de turnos, coordenadas inválidas, peça do adversário, destino ocupado e movimento de dama para frente e para trás.
