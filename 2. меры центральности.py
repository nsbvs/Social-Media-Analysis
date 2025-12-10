
import networkx as nx 
# создаем граф -"звезду"

G = nx.Graph() # Неориентированный граф

# вершина C будет центром, A, B, D - "листья"
# рёбра: центр соединён с каждым листом
edges = [
    ("C", "A"),
    ("C", "B"),
    ("C", "D"),
]

# добавляем рёбра 
G.add_edges_from(edges)

# считаем центральность собственного вектора
centrality = nx.eigenvector_centrality(G, max_iter=1000) # возвращает словарь: {вершина: значение центральности}

print("центральность собственного вектора для вершин графа:")
print("-" * 55)

# отсортируем вершины по убыванию центральности,
for node, value in sorted(centrality.items(), key=lambda x: x[1], reverse=True):
    print(f"Вершина {node}: {value:.4f}")

