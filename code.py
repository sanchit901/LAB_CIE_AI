import heapq

def best_first_search(graph, start, goals, h):
    
    priority_queue = [(h[start], start, [start], 0)]
    visited = set()

    while priority_queue:
        current_h_val, current_node, path, cost = heapq.heappop(priority_queue)

        if current_node in goals:
            return path, cost

        if current_node in visited:
            continue

        visited.add(current_node)

        for neighbor, edge_cost in graph.get(current_node, []):
            if neighbor not in visited:
                new_path = path + [neighbor]
                new_cost = cost + edge_cost
                heapq.heappush(priority_queue, (h[neighbor], neighbor, new_path, new_cost))

    return None, None


graph = {
    'S': [('A', 4), ('B', 1)],
    'B': [('E', 2), ('F', 3)],
    'A': [('C', 1), ('D', 2)],
    'E': [('H', 4), ('G1', 3)],
    'F': [('I', 2), ('G2', 1)],
    'G1': [],
    'G2': [],
    'C': [], 'D': [], 'H': [], 'I': [] 


h = {
    'S': 5, 'A': 4, 'B': 3, 'C': 5, 'D': 4,
    'E': 3, 'F': 2, 'H': 4, 'I': 2,
    'G1': 0, 'G2': 0 
}

start_node = 'S'
goal_nodes = ['G1', 'G2']


path_g1, cost_g1 = best_first_search(graph, start_node, ['G1'], h)
print(f"Path to G1: {path_g1}, Cost: {cost_g1}")


path_g2, cost_g2 = best_first_search(graph, start_node, ['G2'], h)
print(f"Path to G2: {path_g2}, Cost: {cost_g2}")
