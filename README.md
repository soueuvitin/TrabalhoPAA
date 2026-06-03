# 🚛 Planejamento de Entregas com Programação Dinâmica (Mochila 0-1)

**MidWest Logistics S/A** — Grupo 7  
Disciplina: CMP1065 A01 — Projeto e Análise de Algoritmos I  
Professor: Me. Ricardo de Andrade Kratz

---

## 📋 Descrição

Este projeto resolve o **Problema da Mochila 0-1** aplicado ao planejamento de cargas de um caminhão de 2.500 kg. O objetivo é selecionar quais cargas embarcar para **maximizar o valor total transportado** sem exceder a capacidade do veículo.

Cada carga é indivisível — ou entra inteira ou não entra (daí o nome *0-1*). Isso diferencia o problema da versão fracionada, onde a heurística gulosa seria suficiente.

---

## 📦 Dados de Entrada

O arquivo `dados_cargas.csv` contém 6 cargas disponíveis:

| ID | Descrição               | Peso (kg) | Valor (R$) |
|----|-------------------------|-----------|------------|
| P1 | Medicamentos DF         | 400       | 900        |
| P2 | Eletrônicos GO          | 700       | 1.200      |
| P3 | Fertilizantes MT        | 1.200     | 1.500      |
| P4 | Peças automotivas MS    | 500       | 1.000      |
| P5 | Bebidas MT              | 900       | 1.100      |
| P6 | Alimentos GO            | 300       | 700        |

**Capacidade do caminhão:** 2.500 kg

---

## ⚙️ Algoritmos Implementados

### 1. Programação Dinâmica (tabulação *bottom-up*)

Preenche uma matriz `dp[i][c]` onde cada célula representa o melhor valor possível usando as `i` primeiras cargas com capacidade `c`.

```
se peso_i <= c:
    dp[i][c] = max( dp[i-1][c], dp[i-1][c - peso_i] + valor_i )
senão:
    dp[i][c] = dp[i-1][c]
```

- **Complexidade de tempo:** O(n · W)  
- **Complexidade de espaço:** O(n · W)  
- **Garante a solução ótima** ✅

### 2. Heurística Gulosa (razão valor/peso)

Ordena as cargas pela melhor razão valor/peso e vai embarcando enquanto couber. Rápido, mas **não garante o ótimo** na versão 0-1.

- **Complexidade:** O(n log n)  
- **Pode falhar** quando uma escolha localmente ótima bloqueia uma combinação globalmente melhor ⚠️

---

## 🔍 Conceitos Teóricos Abordados

- **Subproblemas sobrepostos:** a recursão ingênua recalcula os mesmos estados `(i, c)` repetidamente, chegando a O(2ⁿ) chamadas.
- **Subestrutura ótima:** a solução ótima de `(i, c)` é composta das soluções ótimas de subproblemas menores.
- **Memoization vs. Tabulação:** memoization = recursão *top-down* com cache; tabulação = preenchimento *bottom-up* da matriz. Ambas O(n · W).
- **Mochila Fracionada vs. 0-1:** na fracionada, o guloso é ótimo; na 0-1, não há fração para "completar" a capacidade, e o guloso pode falhar.

---

## 📂 Estrutura do Projeto

```
.
├── grupo7_mochila_01.py   # Código principal
├── dados_cargas.csv       # Dados das cargas (gerado a partir do .xlsx)
└── README.md
```

---

## ▶️ Como Executar

**Pré-requisitos:** Python 3.8+

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio

# Execute o programa
python grupo7_mochila_01.py
```

O script lê o `dados_cargas.csv` no mesmo diretório do arquivo `.py`.

---

## 📊 O que o Programa Exibe

1. **Matriz DP completa** — colunas escaladas pelo MDC dos pesos para caber na tela; cada linha mostra a tabela após adicionar uma carga.
2. **Reconstrução passo a passo** — backtracking na matriz para identificar quais cargas compõem a solução ótima.
3. **Comparativo PD × Guloso** — valor total e peso de cada abordagem, com explicação de por que o guloso falha neste caso.
4. **Benchmark** — tempo de execução e memória de pico para n = 10, 50 e 100 itens gerados aleatoriamente, confirmando o crescimento O(n · W).

---

## 👥 Grupo 7

| Integrantes |
|------------|
| *Vitor Hugo Ferreira Lima, Rogério dos Santos, Ana Clara Nery e Mello Figueiredo e Alexandre Dantas* |

---

## 📄 Licença

Projeto acadêmico — CMP1065 A01 / 2025. Uso livre para fins educacionais.
