import random
from task_1 import metro

weighted_graph = {}

for node in metro.nodes():
    weighted_graph[node] = {}

for u, v in metro.edges():
    travel_time = random.randint(2, 4)

    transfer_penalty = 7 if len(metro[u]) > 2 or len(metro[v]) > 2 else 0

    weight = travel_time + transfer_penalty

    weighted_graph[u][v] = weight
    weighted_graph[v][u] = weight  # undirected graph


def dijkstra(graph, start):
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    unvisited = list(graph.keys())

    while unvisited:
        current_vertex = min(unvisited, key=lambda vertex: distances[vertex])

        if distances[current_vertex] == float('infinity'):
            break

        for neighbor, weight in graph[current_vertex].items():
            distance = distances[current_vertex] + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance

        unvisited.remove(current_vertex)

    return distances


# Testing
start_station = "Академмістечко"

distances = dijkstra(weighted_graph, start_station)

print(f"Shortest travel time from '{start_station}':\n")

for station, time in sorted(distances.items(), key=lambda x: x[1]):
    print(f"{station}: {time} minutes")
