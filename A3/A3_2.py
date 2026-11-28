import sys
from collections import deque

from A3_0 import Grafo

INF = float('inf')


def hopcroft_karp(grafo):
    """Emparelhamento máximo em grafo bipartido pelo algoritmo de Hopcroft-Karp.

    Para n vértices, os vértices 1..|n/2| formam a primeira parte X e os
    demais formam a segunda parte Y.
    """
    vertices = sorted(grafo.vertices)
    n = len(vertices)
    metade = n // 2

    X = vertices[:metade]
    Y = vertices[metade:]
    conjunto_y = set(Y)

    adj = {}
    for x in X:
        vizinhos_y = sorted({y for y in grafo.vizinhos(x) if y in conjunto_y})
        adj[x] = vizinhos_y

    mate = {v: None for v in vertices}
    dist = {}

    def bfs():
        fila = deque()
        for x in X:
            if mate[x] is None:
                dist[x] = 0
                fila.append(x)
            else:
                dist[x] = INF
        dist[None] = INF

        while fila:
            x = fila.popleft()
            if dist[x] < dist[None]:
                for y in adj[x]:
                    vizinho = mate[y]
                    if dist.get(vizinho, INF) == INF:
                        dist[vizinho] = dist[x] + 1
                        if vizinho is not None:
                            fila.append(vizinho)

        return dist[None] != INF

    def dfs(x):
        if x is None:
            return True

        for y in adj[x]:
            vizinho = mate[y]
            if dist.get(vizinho, INF) == dist[x] + 1:
                if dfs(vizinho):
                    mate[y] = x
                    mate[x] = y
                    return True

        dist[x] = INF
        return False

    while bfs():
        for x in X:
            if mate[x] is None:
                dfs(x)

    pares = sorted((x, mate[x]) for x in X if mate[x] is not None)
    return pares


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 A3_2.py <arquivo>", file=sys.stderr)
        return

    grafo = Grafo()
    grafo.ler_arquivo(sys.argv[1])

    pares = hopcroft_karp(grafo)

    print(len(pares))
    print(", ".join("%d-%d" % (x, y) for (x, y) in pares))


if __name__ == "__main__":
    main()
