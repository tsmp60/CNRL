import math
import pygame
from stable_baselines3 import PPO 
from car_sim.enviroment import CarNavigationEnv
from car_sim.settings import (
    BACKGROUND_COLOR,
    CAR_COLOR,
    CELL_SIZE,
    FRAME_RATE,
    GOAL_COLOR,
    GRID_COLOR,
    HUD_HEIGHT,
    ROAD_COLOR,
    ROUTE_COLOR,
    START_COLOR,
    TEXT_COLOR,
    TIME_STEP,
    WALL_COLOR,
    WINDOW_PADDING,
)

def world_to_screen(position_x, position_y):
    screen_x = WINDOW_PADDING + position_x * CELL_SIZE
    screen_y = HUD_HEIGHT + WINDOW_PADDING + position_y * CELL_SIZE
    return round(screen_x), round(screen_y)


def draw_world(screen, world):
    for row_index in range(world.rows):
        for column_index in range(world.columns):
            cell_value = world.frid[row_index][column_index]
            cell_color = WALL_COLOR if cell_value == 1 else ROAD_COLOR

            cell_rectangle = pygame.Rect(
                WINDOW_PADDING + column_index * CELL_SIZE,
                HUD_HEIGHT + WINDOW_PADDING + row_index * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
            )
            pygame.draw.rect(screen, cell_color, cell_rectangle)
            pygame.draw.rect(screen, GRID_COLOR, cell_rectangle, 1)


def test_map_window():
    pygame.init()
    enviroment = CarNavigationEnv()
    window_width = (
        enviroment.world.columns * CELL_SIZE
        + WINDOW_PADDING * 2
    )
    window_height = (
        HUD_HEIGHT
        + enviroment.world.rows * CELL_SIZE
        + WINDOW_PADDING * 2
    )
    screen = pygame.display