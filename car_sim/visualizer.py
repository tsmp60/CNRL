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
            cell_value = world.grid[row_index][column_index]
            cell_color = WALL_COLOR if cell_value == 1 else ROAD_COLOR

            cell_rectangle = pygame.Rect(
                WINDOW_PADDING + column_index * CELL_SIZE,
                HUD_HEIGHT + WINDOW_PADDING + row_index * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
            )
            pygame.draw.rect(screen, cell_color, cell_rectangle)
            pygame.draw.rect(screen, GRID_COLOR, cell_rectangle, 1)


def draw_route(screen, enviroment):
    route_points = [
        world_to_screen(position_x, position_y)
        for position_x, position_y in enviroment.waypoints
    ]

    if len(route_points) > 1:
        pygame.draw.lines(
            screen, ROUTE_COLOR, False, route_points, 4
        )
    for route_point in route_points:
        pygame.draw.circle(screen, ROAD_COLOR, route_point, 4)


def draw_markers(screen, world):
    start_position = world.cell_to_position(world.start_cell)
    goal_position = world.cell_to_position(world.goal_cell)
    
    start_pixel = world_to_screen(*start_position)
    goal_pixel = world_to_screen(*goal_position)

    marker_radius = CELL_SIZE // 5
    pygame.draw.circle(screen, START_COLOR, start_pixel, marker_radius)
    pygame.draw.circle(screen, GOAL_COLOR, goal_pixel, marker_radius)


def draw_car(screen, Vehicle):
    car_image = pygame.Surface((28, 16), pygame.SRCALPHA)
    car_shape = [(28, 8), (5, 1), (8, 8), (5, 15)]
    pygame.draw.polygon(car_image, CAR_COLOR, car_shape)

    rotation_degrees = -math.degrees(Vehicle.heading)
    rotated_image = pygame.transform.rotate(
        car_image, rotation_degrees
    )
    car_pixel = world_to_screen(Vehicle.x, Vehicle.y)
    car_rectangle = rotated_image.get_rect(center=car_pixel)
    screen.blit(rotated_image, car_rectangle)


def draw_text(screen, font, message, position_x, position_y):
    text_image = font.render(message, True, TEXT_COLOR)
    screen.blit(text_image, (position_x, position_y))

def draw_hud(screen, font, enviroment, status_text):
    pygame.draw.rect(
        screen, BACKGROUND_COLOR,
        pygame.Rect(0, 0, screen.get_width(), HUD_HEIGHT)
    )
    draw_text(
        screen, font,
        f"Speed: {enviroment.Vehicle.speed:.2f}",
        16, 12,
    )
    draw_text(
        screen, font,
        f"Step: {enviroment.step_count}",
        200, 12,
    )
    draw_text(
        screen, font, status_text,
        16, 48,
    )

def main():
    pygame.init()
    enviroment = CarNavigationEnv()
    model = PPO.load('models/car_ppo', device='cpu')

    window_width = (
        enviroment.world.columns * CELL_SIZE
        + WINDOW_PADDING * 2
    )
    window_height = (
        HUD_HEIGHT
        + enviroment.world.rows * CELL_SIZE
        + WINDOW_PADDING * 2
    )
    screen = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption('Car Navigation Sim')

    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 26)
    observation, info = enviroment.reset()
    terminated = False
    truncated = False
    running = True
    paused = False
    status_text = 'Running'
    simulation_accumulator = 0.0

    while running:
        elapsed_seconds = clock.tick(FRAME_RATE) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    observation, info = enviroment.reset()
                    terminated = False
                    truncated = False
                    simulation_accumulator = 0.0
                    status_text = 'Running'
                    paused = False 

        if not paused and status_text == 'Running':
            simulation_accumulator += elapsed_seconds

            while (simulation_accumulator >= TIME_STEP
                and not terminated
                and not truncated
                ):
                action, _state = model.predict(
                    observation, deterministic=True
                )
                observation, reward, terminated, truncated, info = (
                    enviroment.step(action)
                )
                simulation_accumulator -= TIME_STEP

            if terminated or truncated:
                if info['reached_goal']:
                    status_text = 'Destination reached, press R to restart'
                elif info['collision']:
                    status_text = 'Collision, press R to restart'
                else:
                    status_text = 'Step limit reached, press R to restart'
                paused = True

        screen.fill(BACKGROUND_COLOR)
        draw_world(screen, enviroment.world)
        draw_route(screen, enviroment)
        draw_markers(screen, enviroment.world)
        draw_car(screen, enviroment.Vehicle)
        draw_hud(screen, font, enviroment, status_text)
        pygame.display.flip()
        
    enviroment.close()
    pygame.quit()

if __name__ == '__main__':
    main()