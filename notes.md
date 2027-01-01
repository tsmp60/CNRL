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

# now PPO training script (train.py)
python -m car_sim.train
Using cpu device
Wrapping the env in a DummyVecEnv.
---------------------------------
| rollout/           |          |
|    ep_len_mean     | 184      |
|    ep_rew_mean     | -15.5    |
| time/              |          |
|    fps             | 1231     |
|    iterations      | 1        |
|    time_elapsed    | 0        |
|    total_timesteps | 1024     |
---------------------------------
-------------at the end------------
-----------------------------------------
| rollout/                |             |
|    ep_len_mean          | 256         |
|    ep_rew_mean          | -11.7       |
| time/                   |             |
|    fps                  | 835         |
|    iterations           | 5           |
|    time_elapsed         | 6           |
|    total_timesteps      | 5120        |
| train/                  |             |
|    approx_kl            | 0.010370942 |
|    clip_fraction        | 0.0979      |
|    clip_range           | 0.2         |
|    entropy_loss         | -2.83       |
|    explained_variance   | 0.642       |
|    learning_rate        | 0.0003      |
|    loss                 | 0.681       |
|    n_updates            | 40          |
|    policy_gradient_loss | -0.0098     |
|    std                  | 0.997       |
|    value_loss           | 2.2         |
-----------------------------------------
Model saved to models/car_ppo.zip

python -m car_sim.evaluate
Goals reached: 0/20
Collisions: 0/20
Success rate: 0.0%
Results saved to outputs/evaluation_results.csv


python -m car_sim.visualizer

###### IT"SSSSSSSSS DONEEEEEEEEEEE #######