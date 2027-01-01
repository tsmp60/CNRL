import unittest

import numpy as np 

from car_sim.enviroment import CarNavigationEnv
# I forgot there us a 'n' after 'ro' / now I have to work with it

class EnviromentTests(unittest.TestCase):
    def setUp(self):
        self.enviroment = CarNavigationEnv()

    def tearDown(self):
        self.enviroment.close()

    def test_rest_return_valid_ovservation(self):
        observation, info = self.enviroment.reset(seed=10)

        self.assertTrue(
            self.enviroment.observation_space.contains(observation)
        )
        self.assertEqual(observation.shape, (8,))
        self.assertIsInstance(info, dict)

    def test_step_returns_five_values(self):
        self.enviroment.reset(seed=11)
        action = np.array([0.0, 0.5], dtype=np.float32)

        result = self.enviroment.step(action)

        self.assertEqual(len(result), 5)
        observation, reward, terminated, truncated, info = result
        self.assertTrue(
            self.enviroment.observation_space.contains(observation)
        )
        self.assertIsInstance(reward, float)
        self.assertIsInstance(terminated, bool)
        self.assertIsInstance(truncated, bool)
        self.assertIsInstance(info, dict)