from collections import deque
import time

MOVES = [
    (-1, 0),  # up
    (1, 0),   # down
    (0, -1),  # left
    (0, 1)    # right
]


def bfs(environment):

    start_time = time.time()

    start = environment.start
    goal = environment.goal

    queue = deque()
    queue.append(start)

    visited = set()
    visited.add(start)

    parent = {}

    nodes_expanded = 0

    while queue:

        current = queue.popleft()

        nodes_expanded += 1

        if current == goal:

            path = []

            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(start)
            path.reverse()

            end_time = time.time()

            return {
                "path": path,
                "path_length": len(path),
                "nodes_expanded": nodes_expanded,
                "execution_time": end_time - start_time
            }

        for move in MOVES:

            new_x = current[0] + move[0]
            new_y = current[1] + move[1]

            neighbor = (new_x, new_y)

            if neighbor not in visited and environment.is_valid(neighbor):

                visited.add(neighbor)

                parent[neighbor] = current

                queue.append(neighbor)

    return None