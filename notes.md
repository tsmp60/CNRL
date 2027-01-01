## Notes while making the project -- feel free to ignore it --

# I am building an algorithm that finds path

# world.py checks for the map and if everything okay and acording to the rule or not

# the path finding is working, I need to improve more

# debugg the system for a few minutes caus it had many typo and errors

python -c "from car_sim.world import GridWorld, DEFAULT_LAYOUT; w = GridWorld(DEFAULT_LAYOUT); print('row:', len(w.grid)); print('Columns:', len(w.grid[0])); print('Start:', w.start_cell); print('GOal;', w.goal_cell)"
row: 14
Columns: 20
Start: (1, 1)
GOal; (12, 15)


python -m unittest discover -s tests -v

test_every_route_cell_is_walkable (test_pathfinding.PathfindingTests.test_every_route_cell_is_walkable) ... ok
test_neighboring_route_cells_are_adjacent (test_pathfinding.PathfindingTests.test_neighboring_route_cells_are_adjacent) ... ok
test_path_starts_and_ends_correctly (test_pathfinding.PathfindingTests.test_path_starts_and_ends_correctly) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.002s

OK

python -c "from car_sim.vehicle import Vehicle; car = Vehicle(1.5, 2.5); car.update([0.0, 1.0], 0.1); print(car.x, car.y, car.speed)"

1.52 2.5 0.2


# I named the environment.py enviroment.py / I forgot there us a 'n' after 'ro' / so now I have to work with it

python -m unittest discover -s tests -v
test_rest_return_valid_ovservation (test_enviroment.EnviromentTests.test_rest_return_valid_ovservation) ... ok
test_step_returns_five_values (test_enviroment.EnviromentTests.test_step_returns_five_values) ... ok
test_every_route_cell_is_walkable (test_pathfinding.PathfindingTests.test_every_route_cell_is_walkable) ... ok
test_neighboring_route_cells_are_adjacent (test_pathfinding.PathfindingTests.test_neighboring_route_cells_are_adjacent) ... ok
test_path_starts_and_ends_correctly (test_pathfinding.PathfindingTests.test_path_starts_and_ends_correctly) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.008s

OK