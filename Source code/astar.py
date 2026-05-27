import heapq
import time

MOVES = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]


def heuristic(a, b):

    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(environment):

    start_time = time.time()

    start = environment.start
    goal = environment.goal

    open_list = []

    heapq.heappush(open_list, (0, start))

    came_from = {}

    g_cost = {
        start: 0
    }

    f_cost = {
        start: heuristic(start, goal)
    }

    visited = set()

    nodes_expanded = 0

    while open_list:

        current = heapq.heappop(open_list)[1]

        nodes_expanded += 1

        if current == goal:

            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()

            end_time = time.time()

            return {
                "path": path,
                "path_length": len(path),
                "nodes_expanded": nodes_expanded,
                "execution_time": end_time - start_time
            }

        visited.add(current)

        for move in MOVES:

            neighbor = (
                current[0] + move[0],
                current[1] + move[1]
            )

            if not environment.is_valid(neighbor):
                continue

            if neighbor in visited:
                continue

            tentative_g = g_cost[current] + 1

            if neighbor not in g_cost or tentative_g < g_cost[neighbor]:

                came_from[neighbor] = current

                g_cost[neighbor] = tentative_g

                f_cost[neighbor] = (
                    tentative_g +
                    heuristic(neighbor, goal)
                )

                heapq.heappush(
                    open_list,
                    (f_cost[neighbor], neighbor)
                )

    return None