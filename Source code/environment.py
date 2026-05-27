import numpy as np
import random

GRID_SIZE = 100

FREE = 0
STATIC_OBSTACLE = 1
DYNAMIC_OBSTACLE = 2

class Environment:
    def __init__(self):
        self.grid = np.zeros((GRID_SIZE, GRID_SIZE), dtype=int)

        self.start = (0, 0)
        self.goal = (99, 99)

        self.dynamic_obstacles = []

        self.place_static_obstacles()
        self.place_dynamic_obstacles()

    def place_static_obstacles(self):
        obstacle_count = int(GRID_SIZE * GRID_SIZE * 0.25)

        count = 0

        while count < obstacle_count:
            x = random.randint(0, GRID_SIZE - 1)
            y = random.randint(0, GRID_SIZE - 1)

            if (x, y) != self.start and (x, y) != self.goal:
                if self.grid[x][y] == FREE:
                    self.grid[x][y] = STATIC_OBSTACLE
                    count += 1

    def place_dynamic_obstacles(self):
        for _ in range(5):
            while True:
                x = random.randint(0, GRID_SIZE - 1)
                y = random.randint(0, GRID_SIZE - 1)

                if self.grid[x][y] == FREE:
                    self.grid[x][y] = DYNAMIC_OBSTACLE

                    obstacle = {
                        "position": [x, y],
                        "direction": random.choice([
                            (1, 0),
                            (-1, 0),
                            (0, 1),
                            (0, -1)
                        ])
                    }

                    self.dynamic_obstacles.append(obstacle)
                    break

    def update_dynamic_obstacles(self):
        for obstacle in self.dynamic_obstacles:
            x, y = obstacle["position"]
            dx, dy = obstacle["direction"]

            new_x = x + dx
            new_y = y + dy

            if (
                0 <= new_x < GRID_SIZE and
                0 <= new_y < GRID_SIZE and
                self.grid[new_x][new_y] == FREE and
                (new_x, new_y) != self.start and
                (new_x, new_y) != self.goal
            ):
                self.grid[x][y] = FREE

                obstacle["position"] = [new_x, new_y]

                self.grid[new_x][new_y] = DYNAMIC_OBSTACLE
            else:
                obstacle["direction"] = random.choice([
                    (1, 0),
                    (-1, 0),
                    (0, 1),
                    (0, -1)
                ])

    def is_valid(self, position):
        x, y = position

        return (
            0 <= x < GRID_SIZE and
            0 <= y < GRID_SIZE and
            self.grid[x][y] == FREE
        )