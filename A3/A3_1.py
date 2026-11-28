import sys
from collections import deque

from A3_0 import Grafo

EPS = 1e-9


def edmonds_karp(grafo, s, t):
    """Fluxo máximo de s para t pelo algoritmo de Edmonds-Karp."""
    if s == t or s not in grafo.vertices or t not in grafo.vertices:
        return 0.0

    # Rede residual representada por listas de adjacência de arestas.
    # Cada aresta original gera uma aresta reversa de capacidade 0 (índice ^ 1).
    adj = {v: [] for v in grafo.vertices}
    destino = []
    capacidade = []

    def adicionar_aresta_residual(u, v, c):
        adj[u].append(len(destino))
        destino.append(v)
        capacidade.append(c)
        adj[v].append(len(destino))
        destino.append(u)
        capacidade.append(0.0)

    for (u, v, c) in grafo.arcos():
        if u != v and c > 0:
            adicionar_aresta_residual(u, v, float(c))

    fluxo_total = 0.0

    while True:
        pai = {s: None}
        aresta_pai = {}
        fila = deque([s])

        while fila and t not in pai:
            u = fila.popleft()
            for eid in adj[u]:
                v = destino[eid]
                if v not in pai and capacidade[eid] > EPS:
                    pai[v] = u
                    aresta_pai[v] = eid
                    fila.append(v)

        if t not in pai:
            break

        # Capacidade residual do caminho aumentante.
        gargalo = float('inf')
        v = t
        while v != s:
            eid = aresta_pai[v]
            if capacidade[eid] < gargalo:
                gargalo = capacidade[eid]
            v = pai[v]

        # Atualização das capacidades residuais.
        v = t
        while v != s:
            eid = aresta_pai[v]
            capacidade[eid] -= gargalo
            capacidade[eid ^ 1] += gargalo
            v = pai[v]

        fluxo_total += gargalo

    return fluxo_total


def formatar_numero(valor):
    if abs(valor - round(valor)) < 1e-9:
        return str(int(round(valor)))
    return ('%g' % valor)


def main():
    if len(sys.argv) < 4:
        print("Uso: python3 A3_1.py <arquivo> <origem> <destino>", file=sys.stderr)
        return

    grafo = Grafo(dirigido=True)
    grafo.ler_arquivo(sys.argv[1])

    s = int(sys.argv[2])
    t = int(sys.argv[3])

    print(formatar_numero(edmonds_karp(grafo, s, t)))


if __name__ == "__main__":
    main()
