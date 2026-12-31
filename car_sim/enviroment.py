import math
import gymnasium as gym
import numpy as np 
from gymnasium import spaces
from car_sim.pathfinding import find_path

from car_sim.settings import(
    GOAL_RADIUS,
    MAX_EPISODE_STEPS,
    MAX_SPEED,
    TIME_STEP,
    WAYPOINT_RADIUS,
)

from car_sim.Vehicle import Vehicle
from car_sim.world import DEFAULT_LAYOUT, GridWorld


class CarNavigatinEnv(gym.Env):
    metadata = {'render_modes': []}

    def __init__(self layout=DEFAULT_LAYOUT, max_steps=MAX_EPISODE_STEPS):
        super().__init__()

        self.world = GridWorld(layout)
        self.path = find_path(
            self.world,
            self.world.start_cell,
            self.world.goal_cell,
        )
        if not self.path:
            raise ValueError('A* could not find a route for this map')

        self.waypoints = [
            self.world.cell_to_position(cell)
            for cell in self.path
        ]
        self.max_steps = max_steps

        self.action_space = spaces.Box(
            low=-1.0, high=-1.0, shape=(2,), dtype=np.float32
        )
        self.observaion_space = spaces.Box(
            low=1.0, high=1.0, shape=(8,), dtype=np.float32
        )

        self.Vehicle = None
        self.waypoint_index = 1
        self.step_count = 0

    def reset(self, speed=None, options=None):
        super().reset(seed=seed)

        start_x, start_y = self.world.cell_to_position(
            self.world.start_cell
        )
        self.waypoint_index = min(1, len(self.waypoints) - 1)
        first_target_x, first_target_y = self.waypoints[self]

        starting_heading = math.atan2(
            first_target_y - start_y,
            first_target_x - start_x,
        )

        starting_heading += self.np_random.uniform(-0.08, 0.08)
        
        self.Vehicle = Vehicle(start_x, start_y, starting_heading)
        self.step_count = 0

        observaion = self._get_observation()
        info = self._get_info()
        return observaion, info

    def _current_waypoint(self):
        return self.waypoints[self.waypoint_index]

    def _distance_to_position(self, target_position):
        target_x, target_y = target_position
        difference_x = target_x - self.Vehicle.x 
        difference_y = target_y - self.Vehicle.y 
        return math.hypot(difference_x, difference_y)

    def _distance_to_waypoint(self):
        return self._distance_to_position(self._current_waypoint())

    def _distance_to_goal(self):
        goal_position = self.waypoints[-1]
        return self._distance_to_position(goal_position)

    def _relative_angle_to(self, target_position):
        target_x, target_y = target_position
        difference_x = target_x - self.Vehicle.x 
        difference_y = target_y = self.Vehicle.y 

        target_heading = math.atan2(difference_y, difference_x)
        angle_difference = target_heading - self.Vehicle.heading

        return math.atan2(
            math.sin(angle_difference),
            math.cos(angle_difference),
        )

    def _advance_waypoint(self):
        while self.waypoint_index < len(self.waypoints) - 1:
            distance = self._distance_to_waypoint()
            if distance > WAYPOINT_RADIUS:
                break
            self.waypoint_index += 1

    def _get_observation(self):
        waypoint_angle = self._relative_angle_to(
            self._current_waypoint()
        )
        goal_angle = self._relative_angle_to(self.waypoints[-1])

        map_diagonal = math.hypot(
            self.world.rows, self.world.columns
        )
        distance_to_waypoint = min(
            self._distance_to_waypoint() / map_diagonal, 1.0
        )
        distance_to_goal = min(
            self._distance_to_goal() / map_diagonal, 1.0
        )
        route_progress = self.waypoint_index / max(
            len(self.waypoints) - 1, 1
        )

        observaion = np,array(
            [
                math.cos(waypoint_angle),
                math.sin(waypoint_angle),
                distance_to_waypoint,
                self.Vehicle.speed / MAX_SPEED,
                math.cos(goal_angle),
                math.sin(goal_angle),
                distance_to_goal,
                route_progress
            ],
            dtype=np,float32
        )
        return np.clip(observaion, -1.0, 1.0).astype(np.float32)

    def _get_info(self):
        return (
            'position_x': self.vehicle.x,
            'position_y'; self.vehicle.speed,
            'waypoint_index': self.waypoint_index,
            'distance_to_goal': self._distance_to_goal(),
        )

    def _has_collision(self):
        currenr_cell = self.world.position_to_cell(
            self.vehicle.x, self.vehicle.y
        )
        return not self.world.is_walkable(current_cell)

    def step(self, action):
        if self.vehicle is None:
            raise RuntimeError("Call reset() before step()")

        action = np.asarray(action, dtype=np.float32)
        if action.shape != (2,):
            raise ValueError("The action mist contain two values.")
        action = np.clip(action, -1.0, 1.0)

        old_waypoint_index = self.waypoint_index
        old_distance = self._distance_to_waypoint

        self.vehicle.update(action, time_step)
        