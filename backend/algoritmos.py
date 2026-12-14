import heapq


def montar_grafo(arestas):
    grafo = {}
    for origem, destino, custo in arestas:
        grafo.setdefault(origem, []).append((destino, custo))
        grafo.setdefault(destino, []).append((origem, custo))
    return grafo


def dijkstra(arestas, inicio):

    grafo = montar_grafo(arestas)

    distancia = {v: float("inf") for v in grafo}
    distancia[inicio] = 0
    anterior = {v: None for v in grafo}

    fila = [(0, inicio)]
    visitados = set()


    while fila:
        dist_atual, atual = heapq.heappop(fila)

        if atual in visitados:
            continue
        visitados.add(atual)


        for vizinho, custo in grafo[atual]:
            nova_dist = dist_atual + custo
            if nova_dist < distancia[vizinho]:
                distancia[vizinho] = nova_dist
                anterior[vizinho] = atual
                heapq.heappush(fila, (nova_dist, vizinho))

    return distancia, anterior


def montar_caminho(anterior, destino):
    """Volta do destino até a origem seguindo o dicionário 'anterior'."""
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = anterior[atual]
    return list(reversed(caminho))


def kruskal(vertices, arestas):
    pai = {v: v for v in vertices}

    def encontrar(v):
        while pai[v] != v:
            v = pai[v]
        return v

    def unir(a, b):
        pai[encontrar(a)] = encontrar(b)

    arestas_ordenadas = sorted(arestas, key=lambda aresta: aresta[2])
    agm = []
    custo_total = 0

    for origem, destino, custo in arestas_ordenadas:
        if encontrar(origem) != encontrar(destino):
            unir(origem, destino)
            agm.append((origem, destino, custo))
            custo_total += custo
        if len(agm) == len(vertices) - 1:
            break

    return agm, custo_total


if __name__ == "__main__":
    vertices = ["Campinas", "Leme", "Americana", "Sumaré", "Hortolândia"]
    arestas = [
        ("Campinas", "Leme", 4),
        ("Campinas", "Americana", 2),
        ("Leme", "Americana", 1),
        ("Leme", "Sumaré", 5),
        ("Americana", "Sumaré", 8),
        ("Americana", "Hortolândia", 10),
        ("Sumaré", "Hortolândia", 2),
        ("Leme", "Hortolândia", 6),
    ]

    agm, custo_total = kruskal(vertices, arestas)
    print("Kruskal:", agm)
    print("Custo total:", custo_total)  # tem que dar 10

    distancia, anterior = dijkstra(arestas, "Campinas")
    print("Dijkstra até Hortolândia:", distancia["Hortolândia"])  # tem que dar 10
    print("Caminho:", montar_caminho(anterior, "Hortolândia"))

