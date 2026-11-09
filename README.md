# Damas no Terminal

Trabalho da 2ª Avaliação da disciplina **Coding** (Bacharelado em Ciência da Computação, UNINASSAU), sob orientação do Prof. M.Sc. Tiago Martins Ribeiro.

Jogo de **Damas para dois jogadores no mesmo terminal**, escrito em Python. O tabuleiro é uma matriz 8x8 (lista de listas, declarada por extenso e acessada por `tabuleiro[i][j]`), percorrida com `for` aninhado. O programa inteiro roda em um único arquivo, dentro de laços `while`, usando apenas o conteúdo permitido pelo professor.

---

## Integrantes e responsabilidades

| Integrante | GitHub | Bloco | Responsabilidades |
|---|---|---|---|
| Álvaro Sollon Teixeira Araújo | sollonze | A (base) | Matriz 8x8, reinício do tabuleiro, exibição do tabuleiro a cada jogada, leitura validada das coordenadas, comentários nos `for` aninhados, tabela de casos de teste, cenário de demonstração e teste de mesa |
| Elias Gustavo da Silva Pereira | Elias990 | B (regras) | Regras das peças: validação de origem e destino, movimento da pedra e da dama, captura (simples, obrigatória e múltipla) e promoção |
| Argemiro Menescal Lima Neto | Cazenescal | C (fim de jogo) | Contagem de peças, vitória e empate, alternância da vez, placar acumulado, jogar novamente, melhor de 3 e de 5, estatísticas da sessão e este README |

O histórico completo de cada integrante está na aba **Commits** do repositório.

---

## Como executar

Requisito: **Python 3** instalado. Não é preciso instalar nenhuma biblioteca.

1. Baixe ou clone o repositório e abra a pasta do projeto.
2. No Windows, clique na barra de endereço do Explorador de Arquivos, digite `cmd` e pressione Enter. Isso abre o Prompt de Comando já na pasta.
3. Execute:

```
py damas.py
```

Se o comando `py` não for reconhecido, use `python damas.py`. No Mac ou no Linux, use `python3 damas.py`.

No Windows também dá para dar dois cliques em `inicializador.bat`, que apenas executa `py damas.py` na pasta do projeto.

---

## Como jogar

### Menu principal

| Opção | O que faz |
|---|---|
| `1` | Jogar. Em seguida o jogo pergunta o modo: `1` partida avulsa, `2` melhor de 3 ou `3` melhor de 5 |
| `2` | Mostra as regras |
| `3` | Mostra o placar e as estatísticas da sessão |
| `4` | Sai do programa |

Qualquer outra entrada mostra "Opcao invalida!" e o menu volta, sem fechar o programa.

### Como informar uma jogada

O jogo pede **uma informação de cada vez** (digite e aperte Enter). Não se digita tudo em uma linha só.

1. Coluna da origem (letra de `A` a `H`)
2. Linha da origem (número de `0` a `7`)
3. Coluna do destino (letra de `A` a `H`)
4. Linha do destino (número de `0` a `7`)

As letras das colunas aparecem em cima do tabuleiro e os números das linhas aparecem na lateral. A linha 0 fica no topo e a coluna A fica à esquerda. A letra pode ser maiúscula ou minúscula. Exemplo: para mover a peça da casa A5 (coluna A, linha 5) para a casa B4 (coluna B, linha 4), digite `A`, `5`, `B` e `4` (cada um seguido de Enter).

Se a entrada for inválida (letra fora de A a H, número fora de 0 a 7, símbolo ou campo vazio), o jogo avisa e pergunta a mesma informação de novo. Se a jogada for recusada (origem sem peça sua, destino ocupado ou movimento fora da regra), o jogo explica o motivo e **a vez continua com o mesmo jogador**.

Para desistir da partida e voltar ao menu, digite `menu` quando for pedida a **coluna da origem**.

### Símbolos do tabuleiro (e como ler as casas)

| Símbolo | Significado |
|---|---|
| `◉` | Pedra do jogador 1 (P1) |
| `○` | Pedra do jogador 2 (P2) |
| `D1` / `D2` | Dama do jogador 1 / do jogador 2 (a pedra vira dama ao chegar à última linha do adversário) |
| `-` | Casa escura vazia (onde as peças andam) |
| (em branco) | Casa clara (nunca é usada) |

Se `◉` e `○` aparecerem como `?` ou quadrados no Prompt de Comando do Windows, digite `chcp 65001` antes de `py damas.py` ou use o Windows Terminal.

---

## Regras do jogo

### Regras implementadas

1. **Posição inicial:** 12 peças por jogador, sempre a mesma. O jogador 1 (P1) começa embaixo (linhas 5 a 7) e sobe, e o jogador 2 (P2) começa em cima (linhas 0 a 2) e desce. O jogador 1 joga primeiro.
2. **Peças só em casas escuras:** uma casa é escura quando `(linha + coluna) % 2 == 1`.
3. **Pedra:** anda 1 casa na diagonal, **só para a frente**.
4. **Dama:** anda 1 casa em qualquer uma das 4 diagonais.
5. **Captura:** a peça pula uma casa vizinha com peça do adversário e cai na casa vazia logo depois (salto de 2 casas na diagonal). A peça capturada sai do tabuleiro. Pedras e damas capturam nas 4 diagonais, inclusive para trás.
6. **Captura obrigatória:** se o jogador da vez tem qualquer captura disponível, ele é obrigado a capturar. Um movimento simples é recusado com a mensagem "Captura obrigatoria" e a vez continua com o mesmo jogador.
7. **Captura múltipla:** depois de capturar, se a mesma peça puder capturar de novo, o jogador joga outra vez e só essa peça pode se mover.
8. **Promoção:** a pedra do jogador 1 que chega à linha 0 e a pedra do jogador 2 que chega à linha 7 viram dama. Se a pedra chegou lá capturando, a jogada termina ali (não continua a captura).
9. **Fim da partida:**
   * **Vitória:** quando um jogador fica sem peças (a contagem percorre a matriz com `for` aninhado).
   * **Empate:** quando cada jogador tem só 1 peça, ou quando passam 20 jogadas válidas seguidas sem captura.
10. **Melhor de 3 / melhor de 5:** vence a série quem chegar primeiro a `serie // 2 + 1` vitórias (2 em 3, 3 em 5). O empate não conta ponto na série e a partida é jogada de novo.
11. **Reinício:** a cada nova partida, o tabuleiro volta à posição inicial (por `for` aninhado) e o placar acumulado é mantido.

### Limitação conhecida

Se um jogador ficar com peças, mas todas bloqueadas (sem nenhum movimento possível), o jogo não encerra a partida sozinho. Nesse caso, digite `menu` na coluna da origem para sair da partida.

---

## Desafios de lógica escolhidos

1. **Campeonato "Melhor de N":** o jogador escolhe partida avulsa, melhor de 3 ou melhor de 5; o jogo conta as vitórias da série, mostra o placar parcial a cada partida e anuncia o campeão.
2. **Estatísticas da sessão:** no menu (opção `3`), o jogo mostra o número de partidas, as vitórias de cada jogador, os empates, a **maior sequência de vitórias** de cada jogador e o **percentual de vitórias**. Os números ficam guardados enquanto o programa está aberto e são zerados quando ele é fechado.

---

## Restrições de conteúdo respeitadas

O professor permite apenas variáveis (`int`, `float`, `str`, `bool`), operadores, `if`, `while`, `for` com `range()`, matrizes com `for` aninhado e as funções `print()`, `input()`, `int()`, `float()` e `str()`. Por isso o código **não usa**:

* funções criadas pelo aluno (`def`, `lambda`), classes ou orientação a objetos;
* bibliotecas (`import`);
* `try/except`;
* dicionários, tuplas, conjuntos ou listas fora da matriz do tabuleiro;
* métodos de texto ou de lista (`.strip()`, `.lower()`, `.append()`, `.isdigit()`, `.endswith()` etc.);
* *list comprehension*.

Também foram evitados, por segurança, `abs()`, `len()`, `break`, `continue`, *f-strings* e o operador ternário. O valor absoluto é calculado com um `if` que multiplica o número por `-1`.

A validação das coordenadas não usa `try/except`, `.isdigit()` nem `.upper()`. As letras das colunas são comparadas, em uma sequência de `if/elif`, com `"A"`/`"a"` até `"H"`/`"h"`. Os números das linhas são comparados, dentro de um `for`, com `"0"`, `"1"`, ..., `"7"` (`str(n)`). Qualquer entrada que não seja exatamente uma dessas opções é recusada e a pergunta se repete.

---

## Estrutura do repositório

```
damas.py                  programa principal (jogo completo em um único arquivo)
inicializador.bat         atalho para Windows: executa `py damas.py` com dois cliques
README.md                 este arquivo
docs/TESTES.md            casos de teste executados (entrada, resultado esperado e obtido)
docs/entradas_empate.txt  entradas para repetir o empate sem digitar as jogadas
docs/entradas_vitoria.txt entradas para repetir uma partida completa com vitória do jogador 1
docs/entradas_serie.txt   entradas para repetir uma série melhor de 3
```

Para repetir os testes no Windows, execute na pasta do projeto, por exemplo: `py damas.py < docs\entradas_empate.txt`, `py damas.py < docs\entradas_vitoria.txt` ou `py damas.py < docs\entradas_serie.txt`.

---

## Etapas do projeto

| Etapa | Responsável | Situação |
|---|---|---|
| Matriz 8x8, menu, exibição e reinício do tabuleiro | Álvaro | Concluída |
| Laço da partida e leitura validada das coordenadas | Álvaro | Concluída |
| Validação de origem e destino, movimento da pedra e da dama | Elias | Concluída |
| Contagem de peças, vitória, empate, placar, melhor de N e estatísticas | Argemiro | Concluída |
| Comentários nos `for` aninhados e tabela de casos de teste | Álvaro | Concluída |
| Captura (simples, obrigatória e múltipla) e promoção | Elias | Concluída |
| Cenários de demonstração (vitória, série, empate) e teste de mesa | Álvaro | Concluída |
| Atualização final deste README | Argemiro | Concluída |

---

## Uso de inteligência artificial

Com a autorização do professor, o grupo usou ferramentas de inteligência artificial como apoio (explicações, revisão e testes). O código foi lido, executado e testado pelos integrantes, e cada um responde pelo bloco que entregou.
