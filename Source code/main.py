import pygame

from environment import Environment
from visualization import Visualizer
from astar import astar

env = Environment()

visualizer = Visualizer(env)

result = astar(env)

if result:
    path = result["path"]

    print("Path Length:", result["path_length"])
    print("Nodes Expanded:", result["nodes_expanded"])
    print("Execution Time:", result["execution_time"])

else:
    print("No path found")
    path = []

clock = pygame.time.Clock()

running = True

path_index = 0

agent_position = env.start

while running:

    clock.tick(8)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    env.update_dynamic_obstacles()

    if path and path_index < len(path):

        next_position = path[path_index]

        if env.is_valid(next_position) or next_position == env.goal:

            agent_position = next_position
            path_index += 1

        else:
            print("Path blocked. Replanning...")

            env.start = agent_position

            result = astar(env)

            if result:
                path = result["path"]
                path_index = 0
            else:
                print("No new path found")
                running = False

    visualizer.draw(path, agent_position)

pygame.quit()