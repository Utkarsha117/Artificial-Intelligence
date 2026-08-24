import heapq

graph = {
    'A': [('B', 4), ('C', 8)],
    'B': [('D', 2)],
    'C': [('D', 8), ('G', 2)],
    'D': [('G', 5)],
    'G': []
}

h = {
    'A': 4,
    'B': 1,
    'C': 8,
    'D': 2,
    'G': 0
}


def greedy(start, goal):
    queue = []
    heapq.heappush(queue, (h[start], start, [start]))

    visited = set()

    while queue:
        value, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)
        print("Visited:", node)

        if node == goal:
            return path

        for next_node, cost in graph[node]:
            if next_node not in visited:
                heapq.heappush(
                    queue,
                    (h[next_node], next_node, path + [next_node])
                )

    return []


def astar(start, goal):
    queue = []
    heapq.heappush(queue, (h[start], 0, start, [start]))

    visited = set()

    while queue:
        f, g, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)
        print("Visited:", node)

        if node == goal:
            return path, g

        for next_node, cost in graph[node]:

            if next_node not in visited:

                new_g = g + cost
                new_f = new_g + h[next_node]

                heapq.heappush(
                    queue,
                    (new_f, new_g, next_node, path + [next_node])
                )

    return [], 0


start = 'A'
goal = 'G'

print("Greedy Best First Search")
path = greedy(start, goal)
print("Path:", path)

print("\nA* Search")
path, cost = astar(start, goal)
print("Path:", path)
print("Cost:", cost)