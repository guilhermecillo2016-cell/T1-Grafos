import sys
from collections import deque

from A3_0 import Grafo

INF = float('inf')


def bfs(grafo, mate, D, X):
    fila = deque()

    for x in X:
        if mate[x] is None:
            D[x] = 0
            fila.append(x)
        else:
            D[x] = INF

    D[None] = INF

    while len(fila) > 0:
        x = fila.popleft()

        # None representa o "vértice nulo"; ao ser retirado da fila,
        # sua distância é igual a D[None] e nada mais é feito.
        if x is not None and D[x] < D[None]:
            for y in grafo.vizinhos(x):
                if D[mate[y]] == INF:
                    D[mate[y]] = D[x] + 1
                    fila.append(mate[y])

    return D[None] != INF


def dfs(grafo, mate, x, D):
    if x is not None:
        for y in grafo.vizinhos(x):
            if D[mate[y]] == D[x] + 1:
                if dfs(grafo, mate, mate[y], D):
                    mate[y] = x
                    mate[x] = y
                    return True

        D[x] = INF
        return False

    return True


def hopcroft_karp(grafo):
    vertices = sorted(grafo.vertices)
    n = len(vertices)
    X = vertices[:n // 2]

    D = {}
    mate = {}
    for v in vertices:
        D[v] = INF
        mate[v] = None

    m = 0

    while bfs(grafo, mate, D, X):
        for x in X:
            if mate[x] is None:
                if dfs(grafo, mate, x, D):
                    m = m + 1

    return m, mate, X


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 A3_2.py <arquivo>")
        return

    grafo = Grafo()
    grafo.ler_arquivo(sys.argv[1])

    m, mate, X = hopcroft_karp(grafo)

    print(m)

    arestas = []
    for x in X:
        if mate[x] is not None:
            arestas.append(str(x) + "-" + str(mate[x]))

    print(", ".join(arestas))


if __name__ == "__main__":
    main()
