"""
Grupo 7 — Planejamento de Entregas com Programação Dinâmica (Mochila 0-1)
MidWest Logistics S/A
CMP1065 A01 — Projeto e Análise de Algoritmos I — Prof. Me. Ricardo de Andrade Kratz

CONCEITOS
- Programação dinâmica (tabulação): resolve cada subproblema UMA única vez e
  guarda o resultado numa tabela, eliminando recomputações.
- Subproblemas sobrepostos: a versão recursiva da mochila recalcula os mesmos
  estados (i, capacidade) repetidamente; dp[i][c] reaproveita cada um.
- Subestrutura ótima: a solução ótima de (i, c) é composta pelas soluções
  ótimas de (i-1, c) e (i-1, c - peso_i).
- Memoization x tabulação: memoization = recursão top-down com cache;
  tabulação = preenchimento bottom-up da matriz. Ambas O(n·W).
- Mochila FRACIONADA x 0-1: na fracionada pode-se levar um PEDAÇO da carga e o
  guloso por valor/peso é ÓTIMO. Na 0-1 a carga é inteira (tudo ou nada): não dá
  para "completar" a capacidade com uma fração, e o guloso pode falhar.
- Complexidade: tempo O(n·W) e espaço O(n·W). (n = nº de cargas, W = capacidade.)
"""

import csv
import os
import time
import random
import tracemalloc
from dataclasses import dataclass
from math import gcd
from functools import reduce


@dataclass
class Carga:
    id: str
    descricao: str
    peso: int    # kg
    valor: int   # R$


CAPACIDADE = 2500  # kg — limite do caminhão (MidWest Logistics S/A)
ARQUIVO_CSV = "dados_cargas.csv"


# ---------------------------------------------------------------------------
# Leitura de dados externos (CSV)
# ---------------------------------------------------------------------------
def ler_cargas_csv(caminho):
    cargas = []
    with open(caminho, newline="", encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            cargas.append(Carga(
                id=linha["id"],
                descricao=linha["descricao"],
                peso=int(linha["peso_kg"]),
                valor=int(linha["valor"]),
            ))
    return cargas


# ---------------------------------------------------------------------------
# 1) PROGRAMAÇÃO DINÂMICA (tabulação bottom-up)
# ---------------------------------------------------------------------------
def mochila_pd(cargas, capacidade):
    """
    dp[i][c] = melhor valor usando as 'i' primeiras cargas com capacidade 'c'.

        se peso_i <= c:
            dp[i][c] = max( dp[i-1][c]                    # NÃO leva a carga i
                          , dp[i-1][c - peso_i] + valor_i )  # leva a carga i
        senão:
            dp[i][c] = dp[i-1][c]

    Tempo e espaço O(n·W).
    """
    n, W = len(cargas), capacidade
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        wi, vi = cargas[i - 1].peso, cargas[i - 1].valor
        for c in range(W + 1):
            if wi <= c:
                dp[i][c] = max(dp[i - 1][c], dp[i - 1][c - wi] + vi)
            else:
                dp[i][c] = dp[i - 1][c]
    return dp


def reconstruir(dp, cargas, capacidade):
    """
    Reconstrução da solução ótima (backtracking na matriz).
    Da última carga para a primeira: se dp[i][c] != dp[i-1][c], a carga i
    fez diferença -> ela está na solução; desconta o peso e segue.
    Retorna (selecionadas, passos) para exibir o processo passo a passo.
    """
    selecionadas, passos = [], []
    c = capacidade
    for i in range(len(cargas), 0, -1):
        carga = cargas[i - 1]
        entrou = dp[i][c] != dp[i - 1][c]
        passos.append((carga, c, entrou, dp[i][c], dp[i - 1][c]))
        if entrou:
            selecionadas.append(carga)
            c -= carga.peso
    selecionadas.reverse()
    passos.reverse()
    return selecionadas, passos


# ---------------------------------------------------------------------------
# 2) HEURÍSTICA GULOSA (por melhor razão valor/peso)
# ---------------------------------------------------------------------------
def mochila_gulosa(cargas, capacidade):
    ordenadas = sorted(cargas, key=lambda x: x.valor / x.peso, reverse=True)
    selecionadas, restante = [], capacidade
    for carga in ordenadas:
        if carga.peso <= restante:
            selecionadas.append(carga)
            restante -= carga.peso
    return selecionadas


# ---------------------------------------------------------------------------
# Saídas / relatório
# ---------------------------------------------------------------------------
def imprimir_tabela_dp(cargas, capacidade):
    """
    A tabela real teria W+1 = 2501 colunas. Como todos os pesos e a capacidade
    são múltiplos de g = gcd(...), escalamos as colunas por g (resultado idêntico)
    só para caber na tela. Cada coluna representa um múltiplo de g kg.
    Cada LINHA mostra a tabela após considerar mais uma carga (construção item a item).
    """
    g = reduce(gcd, [c.peso for c in cargas] + [capacidade])
    cargas_s = [Carga(c.id, c.descricao, c.peso // g, c.valor) for c in cargas]
    Ws = capacidade // g
    dp = mochila_pd(cargas_s, Ws)

    print(f"MATRIZ DP — colunas escaladas por g = gcd = {g} kg (cada coluna = capacidade em kg)")
    print(f"dp[i][c] = melhor valor (R$) com as i primeiras cargas e capacidade c.")
    print(f"Linha 0 = nenhuma carga; cada linha seguinte ACRESCENTA uma carga (construção item a item).\n")
    print(f"{'carga \\ kg':<12}" + "".join(f"{c * g:>5}" for c in range(Ws + 1)))
    rotulos = ["(vazio)"] + [f"+{c.id}" for c in cargas]
    for i, linha in enumerate(dp):
        print(f"{rotulos[i]:<12}" + "".join(f"{v:>5}" for v in linha))
    print(f"\n>> Valor ótimo = dp[{len(cargas)}][{capacidade}] = R$ {dp[-1][-1]}\n")


def resumo(titulo, selecionadas):
    peso = sum(c.peso for c in selecionadas)
    valor = sum(c.valor for c in selecionadas)
    ids = " + ".join(c.id for c in selecionadas) or "(nenhuma)"
    print(titulo)
    for c in selecionadas:
        print(f"   {c.id}  {c.descricao:<22} {c.peso:>5} kg   R$ {c.valor}")
    print(f"   itens: {ids}")
    print(f"   peso total: {peso} kg / {CAPACIDADE} kg   |   VALOR TOTAL: R$ {valor}\n")
    return valor, peso


def imprimir_reconstrucao(passos):
    print("RECONSTRUÇÃO DA SOLUÇÃO ÓTIMA (passo a passo, da última carga p/ a primeira)")
    for carga, c, entrou, atual, anterior in passos:
        if entrou:
            print(f"   c={c:>5} kg | {carga.id}: dp={atual} ≠ dp_sem={anterior}  "
                  f"-> ENTRA (desconta {carga.peso} kg)")
        else:
            print(f"   c={c:>5} kg | {carga.id}: dp={atual} = dp_sem={anterior}  "
                  f"-> fica de fora")
    print()


def benchmark(tamanhos=(10, 50, 100), capacidade=5000, seed=42):
    """Mede tempo e memória da PD para n crescente (ilustra O(n·W))."""
    random.seed(seed)
    print(f"BENCHMARK da PD (W fixo = {capacidade}; pesos 50–500, valores 100–1000)")
    print(f"{'n itens':>8}{'W':>8}{'n*W':>12}{'tempo (ms)':>14}{'memória pico':>16}")
    for n in tamanhos:
        itens = [Carga(f"X{i}", "rand",
                       random.randint(50, 500), random.randint(100, 1000))
                 for i in range(n)]
        tracemalloc.start()
        t0 = time.perf_counter()
        mochila_pd(itens, capacidade)
        dt = (time.perf_counter() - t0) * 1000
        _, pico = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(f"{n:>8}{capacidade:>8}{n * capacidade:>12}{dt:>14.2f}{pico / 1024:>13.1f} KB")
    print("   -> tempo e memória crescem ~linearmente com n*W, confirmando O(n·W).\n")


def explicacoes(valor_pd, valor_gul, peso_gul):
    print("POR QUE O GULOSO FALHA NA MOCHILA 0-1?")
    print(f"   O guloso ordena por valor/peso e embarca enquanto cabe. Ele pega cedo")
    print(f"   a carga de melhor razão (P6, R$2,33/kg) e fecha em R$ {valor_gul} usando")
    print(f"   {peso_gul} kg — deixando {CAPACIDADE - peso_gul} kg ociosos, pois o que sobra não")
    print(f"   completa nenhuma carga inteira. Essa escolha localmente ótima BLOQUEIA")
    print(f"   uma combinação melhor (a PD acha R$ {valor_pd}). Como as cargas são 0-1")
    print(f"   (tudo ou nada), não há fração para 'preencher a folga' — por isso, ao")
    print(f"   contrário da mochila fracionada, o guloso aqui não garante o ótimo.")
    print(f"   Diferença: R$ {valor_pd - valor_gul} a menos no guloso.\n")
    print("COMO A PD EVITA RECOMPUTAÇÕES?")
    print("   A recursão ingênua knap(i,c) se ramifica em knap(i-1,c) e")
    print("   knap(i-1,c-peso_i); os MESMOS estados (i,c) reaparecem em ramos")
    print("   diferentes (subproblemas sobrepostos), dando até O(2^n) chamadas.")
    print("   A tabulação calcula cada dp[i][c] UMA vez e o reusa — O(n·W). É a")
    print("   mesma economia que a memoization faria de cima para baixo com cache.\n")


def main():
    print("=" * 78)
    print("GRUPO 7 — Mochila 0-1 | MidWest Logistics S/A")
    print(f"Capacidade do caminhão: {CAPACIDADE} kg")
    print("=" * 78 + "\n")

    caminho = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARQUIVO_CSV)
    cargas = ler_cargas_csv(caminho)

    imprimir_tabela_dp(cargas, CAPACIDADE)

    dp = mochila_pd(cargas, CAPACIDADE)
    sel_pd, passos = reconstruir(dp, cargas, CAPACIDADE)
    imprimir_reconstrucao(passos)

    valor_pd, _ = resumo("SOLUÇÃO ÓTIMA (Programação Dinâmica):", sel_pd)
    sel_gul = mochila_gulosa(cargas, CAPACIDADE)
    valor_gul, peso_gul = resumo("SOLUÇÃO GULOSA (valor/peso):", sel_gul)

    explicacoes(valor_pd, valor_gul, peso_gul)
    benchmark()


if __name__ == "__main__":
    main()
