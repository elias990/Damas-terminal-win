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
