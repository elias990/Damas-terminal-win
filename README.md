# Damas no Terminal - UNINASSAU (Coding - 2ª Avaliação)

Projeto desenvolvido para a disciplina de Coding da UNINASSAU, aplicando estruturas de controle, laços aninhados e tratamento rigoroso de entrada no terminal, sem a utilização de funções nativas ou recursos não permitidos.

---

## 👥 Integrantes e Divisão de Tarefas

* **Álvaro Sollon Teixeira Araújo (Bloco A)**
  * **Base do jogo:** Estrutura da matriz 8x8, reinício do tabuleiro, exibição a cada turno, laço da partida e leitura estritamente validada das coordenadas sem `try/except`.
* **Elias Gustavo da Silva Pereira (Bloco B)**
  * **Regras de movimentação:** Validação de peças pertencentes ao jogador da vez, checagem de destino em casas escuras vazias, regras de avanço simples das pedras (P1 sobe, P2 desce) e das damas (qualquer diagonal).
* **Argemiro Menescal Lima Neto (Bloco C)**
  * **Controle de partida e placar:** Lógica de modos (avulsa, melhor de 3, melhor de 5), contagem de peças com `for` aninhado, condições de fim de jogo (eliminação ou 20 rodadas sem captura), alternância de turno, placar geral e estatísticas.

---

## 🚀 Como Executar

Para rodar o jogo, certifique-se de ter o Python 3 instalado e execute no terminal:

```bash
python damas.py
```
Ou executar o arquivo "inicializador.bat"
---

## 📜 Regras do Jogo e Funcionamento

1. **Jogadores:** P1 inicia nas linhas inferiores (5 a 7) e avança subindo; P2 inicia nas linhas superiores (0 a 2) e avança descendo.
2. **Entrada de Coordenadas:** Informe os números referentes às linhas e colunas (de `0` a `7`).
3. **Voltar ao Menu:** Digitar `menu` ao ser solicitada a *linha da origem* interrompe a partida atual e retorna ao menu principal.
4. **Respeito às Restrições Acadêmicas:**
   * Não foram utilizados tratamentos com `try/except`.
   * Não foram utilizadas instruções de salto como `break` ou `continue`.
   * Não foram utilizadas funções de conveniência como `abs()`, `len()`, `.strip()`, `.lower()`, `.endswith()` ou estruturas complexas como tuplas/dicionários.
   * O cálculo de valor absoluto é efetuado com verificação condicional e multiplicação por `-1`.
   * As leituras numéricas garantem a estabilidade do programa comparando a entrada textual diretamente com os numerais válidos de `0` a `7` via laço `for`.

---

## 📊 Modos de Jogo e Estatísticas

* **Partida Avulsa:** Jogo único com opção de reiniciar ao final.
* **Melhor de 3 / Melhor de 5:** O primeiro jogador a atingir a quantidade necessária de vitórias (`serie // 2 + 1`) sagra-se campeão da série.
* **Estatísticas Persistentes (em memória):** Acúmulo de vitórias, empates, maior sequência de vitórias consecutivas de cada jogador e percentual de rendimento.
