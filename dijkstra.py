import heapq
import sys

grafo = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("C", 1), ("D", 5)],
    "C": [("A", 2), ("B", 1), ("D", 8), ("E", 10)],
    "D": [("B", 5), ("C", 8), ("E", 2), ("F", 6)],
    "E": [("C", 10), ("D", 2), ("F", 3)],
    "F": [("D", 6), ("E", 3)],
}

# 1) GRAFO: lista de adjacência -> cada vértice guarda seus vizinhos e pesos
def validar(grafo, origem):
    # Casos básicos de entrada: origem precisa existir e não pode haver peso negativo
    if origem not in grafo:
        raise ValueError(f"Vértice de origem '{origem}' não existe no grafo")
    for vertice, vizinhos in grafo.items():
        for vizinho, peso in vizinhos:
            if peso < 0:
                raise ValueError(
                    f"Aresta {vertice}-{vizinho} tem peso negativo ({peso}): "
                    "Dijkstra não funciona com pesos negativos"
                )

def dijkstra(grafo, origem, mostrar_passos=False):
    validar(grafo, origem)

    # 2) Começa dizendo que todo mundo está "infinitamente longe"...
    distancia = {v: float("inf") for v in grafo}
    anterior = {v: None for v in grafo}   # para montar o caminho depois
    distancia[origem] = 0                 # ...menos a origem (0)

    # 3) Fila de prioridade: sempre devolve o vértice de MENOR distância
    fila = [(0, origem)]

    while fila:
        dist_atual, atual = heapq.heappop(fila)

        # Se já achamos um caminho melhor antes, ignora esta entrada velha
        if dist_atual > distancia[atual]:
            continue

        if mostrar_passos:
            print(f"\nVisitando {atual} (distância {dist_atual})")

        # 4) RELAXAMENTO: passar por 'atual' é melhor para chegar no vizinho?
        for vizinho, peso in grafo[atual]:
            nova = dist_atual + peso
            if nova < distancia[vizinho]:
                if mostrar_passos:
                    antiga = distancia[vizinho]
                    antiga = "inf" if antiga == float("inf") else antiga
                    print(f"   {vizinho}: {antiga} -> {nova} (via {atual})")
                distancia[vizinho] = nova
                anterior[vizinho] = atual
                heapq.heappush(fila, (nova, vizinho))

    return distancia, anterior

def montar_caminho(distancia, anterior, destino):
    if destino not in distancia:
        raise ValueError(f"Vértice de destino '{destino}' não existe no grafo")
    # Inalcançável: não existe caminho
    if distancia[destino] == float("inf"):
        return []
    # Volta de trás pra frente seguindo o "anterior" e inverte no final
    caminho = []
    while destino is not None:
        caminho.append(destino)
        destino = anterior[destino]
    return caminho[::-1]


def testes():
    print("\n=== CASOS DE TESTE ===")

    # Caso normal: resultado conhecido
    dist, ant = dijkstra(grafo, "A")
    assert dist["F"] == 13 and montar_caminho(dist, ant, "F") == ["A", "C", "B", "D", "E", "F"]
    print("OK  A -> F = 13 pelo caminho A-C-B-D-E-F")

    # Origem igual ao destino
    assert dist["A"] == 0 and montar_caminho(dist, ant, "A") == ["A"]
    print("OK  origem = destino: distância 0")

    # Vértice inalcançável (Z não tem ligação com X e Y)
    desconexo = {"X": [("Y", 1)], "Y": [("X", 1)], "Z": []}
    dist, ant = dijkstra(desconexo, "X")
    assert dist["Z"] == float("inf") and montar_caminho(dist, ant, "Z") == []
    print("OK  vértice inalcançável: distância inf, sem caminho")

    # Origem inexistente
    try:
        dijkstra(grafo, "Q")
        assert False
    except ValueError as erro:
        print(f"OK  origem inexistente -> erro: {erro}")

    # Peso negativo
    try:
        dijkstra({"X": [("Y", -2)], "Y": []}, "X")
        assert False
    except ValueError as erro:
        print(f"OK  peso negativo -> erro: {erro}")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        # Modo caminho: python dijkstra_simples.py ORIGEM DESTINO
        origem, destino = sys.argv[1].upper(), sys.argv[2].upper()
        try:
            distancia, anterior = dijkstra(grafo, origem)
            caminho = montar_caminho(distancia, anterior, destino)
        except ValueError as erro:
            print(f"Erro: {erro}")
            sys.exit(1)
        if caminho:
            print(f"Caminho mínimo {origem} -> {destino}: {' -> '.join(caminho)} "
                  f"(distância {distancia[destino]})")
        else:
            print(f"Não existe caminho de {origem} até {destino}")
    else:
        # Modo demonstração: passo a passo a partir de A
        origem = "A"
        distancia, anterior = dijkstra(grafo, origem, mostrar_passos=True)

        print(f"\n=== RESULTADO FINAL (a partir de {origem}) ===")
        for v in grafo:
            caminho = " -> ".join(montar_caminho(distancia, anterior, v))
            print(f"{v}: distância {distancia[v]:>2} | caminho: {caminho}")

        testes()
