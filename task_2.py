from collections import deque
from task_1 import metro


# BFS (recursive)
def bfs_recursive(graph, queue, visited=None, order=None):
    if visited is None:
        visited = set()
    if order is None:
        order = []

    if not queue:
        return order

    vertex = queue.popleft()

    if vertex not in visited:
        visited.add(vertex)
        order.append(vertex)

        unvisited = [n for n in graph[vertex] if n not in visited]
        queue.extend(unvisited)

    return bfs_recursive(graph, queue, visited, order)


# DFS (iterative)
def dfs_iterative(graph, start_vertex):
    visited = set()
    stack = [start_vertex]
    order = []

    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            visited.add(vertex)
            order.append(vertex)
            stack.extend(reversed(list(graph[vertex])))

    return order


# Testing on metro graph
start_station = "Академмістечко"

print("BFS traversal order:")
bfs_result = bfs_recursive(metro, deque([start_station]))
print(" → ".join(bfs_result))

print("\nDFS traversal order:")
dfs_result = dfs_iterative(metro, start_station)
print(" → ".join(dfs_result))
