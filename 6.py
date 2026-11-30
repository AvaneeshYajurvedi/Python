#DFS and BFS using Adjacency Matrix and Adjacency List

from collections import deque
vertices = ["Gate", "Library", "Canteen",
 "Classroom", "Parking"]
n = len(vertices)
# Adjacency Matrix
matrix = [[0] * n for i in range(n)]
# Adjacency List
graph = {v: [] for v in vertices}
edges = [
 ("Gate", "Library"),
 ("Gate", "Parking"),
 ("Library", "Canteen"),
 ("Library", "Classroom"),
 ("Canteen", "Classroom"),
 ("Parking", "Classroom")
]
for u, v in edges:
 i = vertices.index(u)
 j = vertices.index(v)
 matrix[i][j] = 1
 matrix[j][i] = 1
 graph[u].append(v)
 graph[v].append(u)
print("Adjacency Matrix:")
print(" ", vertices)
for i in range(n):
 print(vertices[i], matrix[i])
print("\\nAdjacency List:")
for v in graph:
 print(v, ":", graph[v])
def dfs(vertex, visited):
 visited.add(vertex)
 print(vertex, end=" ")
 for neighbour in graph[vertex]:
 if neighbour not in visited:
 dfs(neighbour, visited)
  def bfs(start):
 visited = set()
 queue = deque([start])
 visited.add(start)
 while queue:
 vertex = queue.popleft()
 print(vertex, end=" ")
 for neighbour in graph[vertex]:
 if neighbour not in visited:
 visited.add(neighbour)
 queue.append(neighbour)
start = input("\\nEnter starting landmark: ")
if start in graph:
 print("\\nDFS Traversal:")
 dfs(start, set())
 print("\\nBFS Traversal:")
bfs(start)
else:
 print("Invalid landmark")
