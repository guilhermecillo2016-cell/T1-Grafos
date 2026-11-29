import sys
from collections import deque

from A3_0 import Grafo


def busca_em_largura(vizinhos_residuais, capacidade_residual, s, t):
    visitado = {}
    anterior = {}
    for v in vizinhos_residuais:
        visitado[v] = False
        anterior[v] = None

    # Configurando o vértice de origem.
    visitado[s] = True
    fila = deque()
    fila.append(s)

    # Propagação das visitas.
    while len(fila) > 0:
        u = fila.popleft()
        for v in vizinhos_residuais[u]:
            if visitado[v] == False and capacidade_residual.get((u, v), 0) > 0:
                visitado[v] = True
                anterior[v] = u

                # Sorvedouro encontrado: monta o caminho aumentante.
                if v == t:
                    p = [t]
                    w = t
                    while w != s:
                        w = anterior[w]
                        p.insert(0, w)
                    return p

                fila.append(v)

    return None


def edmonds_karp(grafo, s, t):
    # A rede residual é guardada nas capacidades c_f(u, v).
    capacidade_residual = {}
    vizinhos_residuais = {}
    for v in grafo.vertices:
        vizinhos_residuais[v] = []

    for (u, v, c) in grafo.arcos():
        if u == v or c <= 0:
            continue

        # Arco direto com a capacidade original.
        capacidade_residual[(u, v)] = capacidade_residual.get((u, v), 0) + float(c)

        # Arco de retorno, que começa com capacidade zero.
        if (v, u) not in capacidade_residual:
            capacidade_residual[(v, u)] = 0.0

        if v not in vizinhos_residuais[u]:
            vizinhos_residuais[u].append(v)
        if u not in vizinhos_residuais[v]:
            vizinhos_residuais[v].append(u)

    F = 0.0

    while True:
        # Procura um caminho aumentante na rede residual.
        p = busca_em_largura(vizinhos_residuais, capacidade_residual, s, t)
        if p is None:
            break

        # Capacidade residual do caminho aumentante.
        fp = float('inf')
        for i in range(len(p) - 1):
            capacidade = capacidade_residual[(p[i], p[i + 1])]
            if capacidade < fp:
                fp = capacidade

        F = F + fp

        # Atualização das capacidades residuais.
        for i in range(len(p) - 1):
            u = p[i]
            v = p[i + 1]
            capacidade_residual[(u, v)] = capacidade_residual[(u, v)] - fp
            capacidade_residual[(v, u)] = capacidade_residual[(v, u)] + fp

    return F


def main():
    if len(sys.argv) < 4:
        print("Uso: python3 A3_1.py <arquivo> <origem> <destino>")
        return

    grafo = Grafo(dirigido=True)
    grafo.ler_arquivo(sys.argv[1])

    s = int(sys.argv[2])
    t = int(sys.argv[3])

    if s not in grafo.vertices or t not in grafo.vertices or s == t:
        print(0)
        return

    fluxo = edmonds_karp(grafo, s, t)

    if fluxo == int(fluxo):
        print(int(fluxo))
    else:
        print(fluxo)


if __name__ == "__main__":
    main()
