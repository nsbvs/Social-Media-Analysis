# перевод матрицы в список
def matrix_list(matrix):
    n = len(matrix)
    adj = []
    for i in range(n):
        adj.append([])   # добавляем пустой список
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            w = matrix[i][j]
            if w != 0:           # есть ребро i в j, 0 - отсутствие ребра (кроме диагонали)
                adj[i].append((j, float(w)))
    return adj

# алгоритм Дейкстры
def dijkstra(adj, start):
    n = len(adj) 
    inf = float('inf')

    dist = [inf] * n # dist[v] - текущее известное расстояние
    prev = [None] * n # prev[v] - откуда пришли в v по кратчайшему пути
    used = [False] * n # used[v] - вершина уже обработана

    dist[start] = 0.0 # р асстояние до стартовой вершины = 0

    # n раз выбираем ещё не обработанную вершину с минимальной dist
    for i in range(n):
        # ищем вершину u с минимальным dist[u], которую ещё не брали
        u = -1
        best_dist = inf
        for i in range(n):
            if not used[i] and dist[i] < best_dist:
                best_dist = dist[i]
                u = i
        # если подходящей вершины нет - оставшиеся недостижимы
        if u == -1:
            break
        used[u] = True
        # пытаемся улучшить расстояния до соседей
        for v, w in adj[u]:
            cand = dist[u] + w
            if cand < dist[v]:
                dist[v] = cand
                prev[v] = u

    return dist, prev


def rec_path(prev, start, target):
    path = []
    v = target
    while v is not None:
        path.append(v)
        if v == start:
            break
        v = prev[v]

    # если до start не дошли - пути нет
    if not path or path[-1] != start:
        return []

    path.reverse()
    return path



# пример 1: граф задан матрицей смежности
matrix = [
    [0, 1, 4, 0],
    [1, 0, 2, 7],
    [4, 2, 0, 3],
    [0, 7, 3, 0],
]

adj1 = matrix_list(matrix)
dist1, prev1 = dijkstra(adj1, start=0)

print("Кратчайшие расстояния от вершины 0 (матрица):", dist1)
print("Путь из 0 в 3:", rec_path(prev1, 0, 3))

# пример 2: сразу список смежности
adj2 = [
    [(1, 10), (2, 3)],        #0
    [(2, 1), (3, 2)],         #1
    [(1, 4), (3, 8), (4, 2)], #2
    [(4, 7)],                 #3
    [(3, 9)]                  #4
]

dist2, prev2 = dijkstra(adj2, start=0)
print("Кратчайшие расстояния от вершины 0 (список):", dist2)
print("Путь из 0 в 3:", rec_path(prev2, 0, 3))
