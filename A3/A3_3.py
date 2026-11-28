import sys
from functools import lru_cache

from A3_0 import Grafo

sys.setrecursionlimit(1_000_000)


def coloracao_lawler(grafo):
    """Coloração mínima de vértices pelo algoritmo de Lawler."""
    vertices = sorted(grafo.vertices)
    n = len(vertices)
    if n == 0:
        return 0, {}, []

    indice = {v: i for i, v in enumerate(vertices)}
    adj = [0] * n
    for v in vertices:
        for u in grafo.vizinhos(v):
            if u in indice and u != v:
                adj[indice[v]] |= 1 << indice[u]

    completo = (1 << n) - 1
    # Adjacência no grafo complementar (sem laços), usada para enumerar
    # conjuntos independentes maximais como cliques maximais do complemento.
    comp = [completo & ~(adj[v] | (1 << v)) for v in range(n)]

    @lru_cache(maxsize=None)
    def conjuntos_independentes_maximais(mascara):
        """Conjuntos independentes maximais do subgrafo induzido por mascara."""
        resultado = []

        # Bron-Kerbosch com pivô sobre o complemento.
        def bk(r, p, x):
            if p == 0 and x == 0:
                resultado.append(r)
                return

            uniao = p | x
            pivo = -1
            melhor = -1
            bits = uniao
            while bits:
                bit = bits & -bits
                u = bit.bit_length() - 1
                qtd = (p & comp[u]).bit_count()
                if qtd > melhor:
                    melhor = qtd
                    pivo = u
                bits ^= bit

            candidatos = p & ~comp[pivo]
            while candidatos:
                bit = candidatos & -candidatos
                v = bit.bit_length() - 1
                bk(r | bit, p & comp[v], x & comp[v])
                p &= ~bit
                x |= bit
                candidatos &= ~bit

        bk(0, mascara, 0)
        return tuple(resultado)

    @lru_cache(maxsize=None)
    def minimo(mascara):
        """Número cromático do subgrafo induzido por mascara."""
        if mascara == 0:
            return 0
        melhor = n + 1
        for independente in conjuntos_independentes_maximais(mascara):
            valor = 1 + minimo(mascara & ~independente)
            if valor < melhor:
                melhor = valor
        return melhor

    total_cores = minimo(completo)

    cores = {}
    mascara = completo
    cor = 1
    while mascara:
        escolhido = None
        melhor = None
        for independente in conjuntos_independentes_maximais(mascara):
            valor = minimo(mascara & ~independente)
            if melhor is None or valor < melhor:
                melhor = valor
                escolhido = independente

        bits = escolhido
        while bits:
            bit = bits & -bits
            cores[vertices[bit.bit_length() - 1]] = cor
            bits ^= bit

        mascara &= ~escolhido
        cor += 1

    return total_cores, cores, vertices


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 A3_3.py <arquivo>", file=sys.stderr)
        return

    grafo = Grafo()
    grafo.ler_arquivo(sys.argv[1])

    total_cores, cores, vertices = coloracao_lawler(grafo)

    print(total_cores)
    print(", ".join(str(cores[v]) for v in vertices))


if __name__ == "__main__":
    main()
