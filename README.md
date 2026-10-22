<<<<<<< HEAD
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
=======
# Damas no Terminal

Trabalho da 2ª Avaliação — Disciplina **Coding** (UNINASSAU, Bacharelado em Ciência da Computação)
Professor: M.Sc. Tiago Martins Ribeiro

## Integrantes e divisão de tarefas

| Integrante | GitHub | Responsabilidade |
|---|---|---|
| Álvaro Sollon Teixeira Araujo | sollonze | Base: matriz, exibição, reinício, menu e validação das coordenadas |
| Elias Gustavo da Silva Pereira | Elias990 | Regras: movimento, captura, captura obrigatória e múltipla, promoção |
| Argemiro Menescal Lima Neto | Cazenescal | Fim de jogo: vitória, empate, placar, melhor de N e estatísticas |

## Como executar

Requisito: Python 3 instalado (nenhuma biblioteca externa).

```
python damas.py
```

## Regras do jogo (em construção)

- Dois jogadores no mesmo terminal, tabuleiro 8x8.
- Pedra anda 1 casa na diagonal para a frente; dama anda 1 casa em qualquer diagonal.
- Captura: pular uma peça adversária para a casa vazia logo atrás; é obrigatória e pode ser múltipla.
- Vence quem eliminar todas as peças do adversário.

## Desafios de lógica escolhidos

- Campeonato "melhor de N" (3 ou 5)
- Estatísticas da sessão

## Restrições de conteúdo

Programa em um único arquivo, sem funções (`def`), sem bibliotecas (`import`), sem `try/except`,
sem listas 1D fora da matriz, sem dicionários/tuplas/conjuntos e sem métodos de lista ou texto.
>>>>>>> f5eb3d44d333226db59e2d46597635f300ffae47
