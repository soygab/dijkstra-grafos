import heapq

grafo = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("C", 1), ("D", 5)],
    "C": [("A", 2), ("B", 1), ("D", 8), ("E", 10)],
    "D": [("B", 5), ("C", 8), ("E", 2), ("F", 6)],
    "E": [("C", 10), ("D", 2), ("F", 3)],
    "F": [("D", 6), ("E", 3)],
}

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
            