import unittest

from car_sim.pathfinding import find_path
from car_sim.world import GridWorld, DEFAULT_LAYOUT


class PathfindingTests(unittest.TestCase):
    def setUp(self):
        self.world = GridWorld(DEFAULT_LAYOUT)

    def test_path_starts_and_ends_correctly(self):
        route = find_path(
            self.world,
            self.world.start_cell,
            self.world.goal_cell,
        )

        self.assertTrue(route)
        self.assertEqual(route[0], self.world.start_cell)
        self.assertEqual(route[-1], self.world.goal_cell)

    def test_every_route_cell_is_walkable(self):
        route = find_path(
            self.world,
            self.world.start_cell,
            self.world.goal_cell,
        )

        for cell in route:
            self.assertTrue(self.world.is_walkable(cell))
    
    def test_neighboring_route_cells_are_adjacent(self):
        route = find_path(
            self.world,
            self.world.start_cell,
            self.world.goal_cell,
        )

        self.assertTrue(route)

        for first_cell, second_cell in zip(route, route[1:]):
            distance = abs(first_cell[0] - second_cell[0])
            distance += abs(first_cell[1] - second_cell[1])
            self.assertEqual(distance, 1)