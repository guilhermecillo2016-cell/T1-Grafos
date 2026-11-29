import sys

from A3_0 import Grafo

sys.setrecursionlimit(1000000)

INF = float('inf')


def listar_conjuntos_independentes_maximais(S, adj, n):
    # S é o conjunto de vértices do subgrafo G' (representado por bits).
    # Todos os subconjuntos de S, em ordem decrescente de cardinalidade.
    subconjuntos = []
    X = S
    while True:
        subconjuntos.append(X)
        if X == 0:
            break
        X = (X - 1) & S

    subconjuntos.sort(key=lambda X: bin(X).count("1"), reverse=True)

    def e_independente(X):
        for v in range(n):
            if X & (1 << v):
                for u in range(n):
                    if X & (1 << u) and u in adj[v]:
                        return False
        return True

    R = []
    removidos = set()

    for X in subconjuntos:
        if X in removidos:
            continue

        if e_independente(X):
            # Remove todos os subconjuntos de X.
            Y = X
            while True:
                removidos.add(Y)
                if Y == 0:
                    break
                Y = (Y - 1) & X

            R.append(X)

    return R


def coloracao_lawler(grafo):
    vertices = sorted(grafo.vertices)
    n = len(vertices)

    if n == 0:
        return 0, {}, []

    # Índice de cada vértice no subconjunto representado por bits.
    indice = {}
    for i in range(n):
        indice[vertices[i]] = i

    adj = []
    for i in range(n):
        adj.append(set())
    for v in vertices:
        for u in grafo.vizinhos(v):
            if u in indice and u != v:
                adj[indice[v]].add(indice[u])

    total = 1 << n

    # X é indexado por f(S), a representação binária do subconjunto S.
    X = [0] * total

    # Guarda qual conjunto independente foi escolhido em cada subconjunto,
    # para depois reconstruir a coloração.
    escolha = [None] * total

    for S in range(1, total):
        X[S] = INF
        # G' = subgrafo induzido por S.
        for I in listar_conjuntos_independentes_maximais(S, adj, n):
            i = S & ~I
            if X[i] + 1 < X[S]:
                X[S] = X[i] + 1
                escolha[S] = I

    # Reconstrói a coloração a partir das escolhas feitas.
    cores = {}
    S = total - 1
    cor = 1
    while S != 0:
        I = escolha[S]
        for v in range(n):
            if I & (1 << v):
                cores[vertices[v]] = cor
        S = S & ~I
        cor = cor + 1

    return X[total - 1], cores, vertices


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 A3_3.py <arquivo>")
        return

    grafo = Grafo()
    grafo.ler_arquivo(sys.argv[1])

    quantidade, cores, vertices = coloracao_lawler(grafo)

    print(quantidade)

    valores = []
    for v in vertices:
        valores.append(str(cores[v]))

    print(", ".join(valores))


if __name__ == "__main__":
    main()
