import networkx as nx  
import numpy as np      


n = 70 # количество вершин графа 
p = 0.25 # вероятность появления ребра между двумя различными вершинами
np.random.seed(42) 

G = nx.erdos_renyi_graph(n, p) # создаём неориентированный граф без петель

degrees = []  # пустой список для степеней вершин

for node, degree in G.degree():
    degrees.append(degree)

assert len(degrees) == n # проверка, что количество степеней совпадает с числом вершин

k_avg_empirical = np.mean(degrees) # средняя степень по определению: k_avg_empirical = (1 / n) * sum_{i=1..n} deg(v_i)

k_avg_theoretical = (n - 1) * p # Для модели Эрдёша–Реньи G(n, p) средняя степень вершины c = (n - 1) * p

print("Параметры модели Эрдёша–Реньи G(n, p):")
print(f"n (число вершин) = {n}")
print(f"p (вероятность ребра) = {p}")
print()

print("Характеристики сгенерированного графа:")
print(f"Число вершин = {G.number_of_nodes()}")
print(f"Число рёбер = {G.number_of_edges()}")

print("Степени вершин:", degrees)

print()
print("Средняя степень вершины:")
print(f"По графу (эмпирически) = {k_avg_empirical:.4f}")
print(f"По формуле (теория) = {k_avg_theoretical:.4f}")


difference = k_avg_empirical - k_avg_theoretical # разница между эмпирическим и теоретическим значениями
print()
print("Разница (эмпирическая - теоретическая): "
      f"{difference:.4f}")
