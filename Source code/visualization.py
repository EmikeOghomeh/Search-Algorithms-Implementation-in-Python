import pygame
from environment import *

CELL_SIZE = 5

WIDTH = GRID_SIZE * CELL_SIZE
HEIGHT = GRID_SIZE * CELL_SIZE

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW=(255,255,0)
PURPLE=(128,0,128)


class Visualizer:

    def __init__(self, env):
        pygame.init()

        self.env = env

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Intelligent Path Planning")

    def draw(self, path=None, agent_position=None):

        self.screen.fill(WHITE)

        for x in range(GRID_SIZE):
            for y in range(GRID_SIZE):

                rect = pygame.Rect(
                    y * CELL_SIZE,
                    x * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

                if self.env.grid[x][y] == STATIC_OBSTACLE:
                    pygame.draw.rect(self.screen, BLACK, rect)

                elif self.env.grid[x][y] == DYNAMIC_OBSTACLE:
                    pygame.draw.rect(self.screen, BLUE, rect)

        start_rect = pygame.Rect(
            self.env.start[1] * CELL_SIZE,
            self.env.start[0] * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )

        goal_rect = pygame.Rect(
            self.env.goal[1] * CELL_SIZE,
            self.env.goal[0] * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )

        pygame.draw.rect(
            self.screen,
            GREEN,
            start_rect,
            border_radius=3
        )

        pygame.draw.rect(
            self.screen,
            RED,
            goal_rect,
            border_radius=3
        )

        pygame.draw.circle(
            self.screen,
            (0, 200, 0),
            (
                self.env.start[1] * CELL_SIZE + CELL_SIZE // 2,
                self.env.start[0] * CELL_SIZE + CELL_SIZE // 2
            ),
            CELL_SIZE // 2
        )

        pygame.draw.circle(
            self.screen,
            (200, 0, 0),
            (
                self.env.goal[1] * CELL_SIZE + CELL_SIZE // 2,
                self.env.goal[0] * CELL_SIZE + CELL_SIZE // 2
            ),
            CELL_SIZE // 2
        )
        if path:

            for position in path:

                x, y = position

                rect = pygame.Rect(
                    y * CELL_SIZE,
                    x * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

                pygame.draw.rect(self.screen, YELLOW, rect)
        if agent_position:

            agent_rect = pygame.Rect(
                agent_position[1] * CELL_SIZE,
                agent_position[0] * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            pygame.draw.rect(
                self.screen,
                PURPLE,
                agent_rect
            )
            start_rect = pygame.Rect(
            self.env.start[1] * CELL_SIZE,
            self.env.start[0] * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )

        goal_rect = pygame.Rect(
            self.env.goal[1] * CELL_SIZE,
            self.env.goal[0] * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )

        pygame.draw.rect(self.screen, GREEN, start_rect)
        pygame.draw.rect(self.screen, RED, goal_rect)
        pygame.display.update()