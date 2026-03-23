import heapq

def space_time_astar(m, start, goal, constraints=[], verbose=True):
    openSet = []
    heapq.heappush(openSet, (0, (0, start)))
    came_from = {}
    steps = 0
    while openSet:
        steps += 1
        _, (t, current) = heapq.heappop(openSet)
        if current == goal:
            if verbose: print(f"Steps taken: {steps}")
            return reconstruct_path(came_from, (t, current))
        for neighbor in m.get_neighbors(current) + [current]:
            if (t + 1, neighbor) in constraints:
                continue
            if (t + 1, neighbor) not in came_from:
                came_from[(t + 1, neighbor)] = (t, current)
                f = 0.9 * t + m.heuristic(neighbor, goal)
                heapq.heappush(openSet, (f, (t + 1, neighbor)))
    raise Exception("No path found")
    return None

def reconstruct_path(came_from, current):
    path = [current[1]]
    while current in came_from:
        current = came_from[current]
        path.append(current[1])
    return path[::-1]

def conflict_based_search(m, starts, goals):
    openSet = [] # (cost, paths, constraints)
    paths = [space_time_astar(m, starts[i], goals[i]) for i in range(len(starts))]
    size = sum(len(p) for p in paths)
    heapq.heappush(openSet, (size, paths, []))
    while openSet:
        _, paths, constraints = heapq.heappop(openSet)
        conflicts = find_conflicts(paths)

def find_conflicts(paths):
    conflicts = []
    max_time = max(len(p) for p in paths)
    for t in range(max_time):
        for i in range(len(paths)):
            for j in range(i + 1, len(paths)):
                pos_i = paths[i][t] if t < len(paths[i]) else paths[i][-1]
                pos_j = paths[j][t] if t < len(paths[j]) else paths[j][-1]
                if pos_i == pos_j:
                    conflicts.append((t, i, j, pos_i))
    return conflicts