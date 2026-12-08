
# Dijkstra – Caminho mínimo em grafos
Implementação do **algoritmo de Dijkstra** em Python para encontrar o caminho mínimo entre vértices de um grafo ponderado, usando **lista de adjacência** e **fila de prioridade** (`heapq`).
Trabalho da disciplina **Complexidade de Algoritmos e Estrutura de Dados** – Engenharia de Software, Universidade Geraldo Di Biase (UGB).
## Sumário
- [Sobre o algoritmo](#sobre-o-algoritmo)
- [Como executar](#como-executar)
- [Grafo de exemplo](#grafo-de-exemplo)
- [Exemplo de saída](#exemplo-de-saída)
- [Estrutura do código](#estrutura-do-código)
- [Casos tratados](#casos-tratados)
- [Complexidade](#complexidade)
- [Materiais](#materiais)
- [Autores](#autores)
- [Referências](#referências)
## Sobre o algoritmo
O Dijkstra calcula a menor distância de um vértice de origem até todos os outros vértices de um grafo com **pesos não negativos**. Ele é um algoritmo guloso:
1. **Inicializa** a origem com distância 0 e os demais vértices com infinito.
2. **Escolhe**, pela fila de prioridade, o vértice ainda não visitado mais próximo da origem.
3. **Relaxa** as arestas desse vértice: se `dist[u] + peso(u, v) < dist[v]`, atualiza a distância de `v` e registra `u` como anterior.
4. **Repete** até a fila esvaziar. O caminho é remontado seguindo o vetor `anterior` do destino até a origem.
Ele é usado em roteamento de redes (protocolo OSPF), sistemas de mapas e GPS e em vários outros problemas de menor custo.
## Como executar
Requer **Python 3**. Usa somente a biblioteca padrão, sem nenhuma instalação extra.
```bash
git clone https://github.com/soygab/dijkstra-grafos.git
cd dijkstra-grafos
# Passo a passo a partir de A, resultado final e casos de teste
python dijkstra_simples.py
# Caminho mínimo entre dois vértices
python dijkstra_simples.py A F
```
> No Linux/macOS, use `python3` se o comando `python` não estiver disponível.
## Grafo de exemplo
Grafo não direcionado com 6 vértices e 9 arestas, definido no início de `dijkstra_simples.py`:
| Aresta | Peso | Aresta | Peso | Aresta | Peso |
|:---:|:---:|:---:|:---:|:---:|:---:|
| A–B | 4 | B–D | 5 | D–E | 2 |
| A–C | 2 | C–D | 8 | D–F | 6 |
| B–C | 1 | C–E | 10 | E–F | 3 |
Em Python, o grafo é um dicionário em que cada vértice aponta para uma lista de pares `(vizinho, peso)`:
```python
grafo = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("C", 1), ("D", 5)],
    ...
}
```
## Exemplo de saída
```
$ python dijkstra_simples.py A F
Caminho mínimo A -> F: A -> C -> B -> D -> E -> F (distância 13)
```
Distâncias finais a partir de **A**:
| Vértice | Distância | Caminho |
|:---:|:---:|---|
| A | 0 | A |
| B | 3 | A → C → B |
| C | 2 | A → C |
| D | 8 | A → C → B → D |
| E | 10 | A → C → B → D → E |
| F | 13 | A → C → B → D → E → F |
O passo mais interessante é quando **B cai de 4 para 3**: ir direto de A para B custa 4, mas passar por C custa 2 + 1 = 3.
## Estrutura do código
| Função | O que faz |
|---|---|
| `validar(grafo, origem)` | Recusa origem inexistente e arestas com peso negativo |
| `dijkstra(grafo, origem, mostrar_passos=False)` | Núcleo do algoritmo; devolve os dicionários `distancia` e `anterior` |
| `montar_caminho(distancia, anterior, destino)` | Reconstrói o caminho até o destino (lista vazia se inalcançável) |
| `testes()` | Casos de teste automatizados com `assert` |
A linha `if dist_atual > distancia[atual]: continue` implementa a **remoção preguiçosa**: como o `heapq` não permite diminuir a prioridade de um item, uma nova entrada é inserida e a antiga é ignorada quando sai da fila.
## Casos tratados
| Caso | Comportamento |
|---|---|
| Origem igual ao destino | Distância 0, caminho com um único vértice |
| Vértice inalcançável | Distância infinita e mensagem "Não existe caminho" |
| Origem ou destino inexistente | `ValueError` com mensagem explicativa |
| Aresta com peso negativo | `ValueError` (Dijkstra não suporta pesos negativos) |
## Complexidade
Sendo **V** o número de vértices e **E** o número de arestas:
| | Complexidade | Por quê |
|---|---|---|
| **Tempo** | O((V + E) log V) | Até E inserções no heap, cada push/pop custa O(log V) |
| **Espaço** | O(V + E) | Lista de adjacência O(V + E), dicionários O(V), heap até O(E) |
Comparação com outras formas de escolher o vértice mais próximo:
| Estrutura | Tempo | Indicada para |
|---|---|---|
| Vetor com busca linear | O(V²) | Grafos muito densos |
| **Heap binário (este projeto)** | **O((V + E) log V)** | Grafos esparsos |
| Heap de Fibonacci | O(E + V log V) | Ótimo teórico, pouco usado na prática |
## Materiais
- Relatório técnico: *[inserir link]*
- Slides da apresentação: *[inserir link]*
- Vídeo da apresentação: *[inserir link]*
## Autores
| Nome | Matrícula |
|---|---|
| Gabriel Assis | 2025101482 |
| Arthur Souza | 2025101367 |
| Julia Oliveira | 2025101351 |
## Referências
- CORMEN, T. H. et al. *Algoritmos: teoria e prática*. 3. ed. Rio de Janeiro: Elsevier, 2012.
- DIJKSTRA, E. W. A note on two problems in connexion with graphs. *Numerische Mathematik*, v. 1, p. 269–271, 1959.
- Documentação do Python – [`heapq`](https://docs.python.org/3/library/heapq.html).
Displaying README.md.
