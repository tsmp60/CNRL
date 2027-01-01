import csv
from pathlib import Path 
from stable_baselines3 import PPO 
from car_sim.enviroment import CarNavigationEnv

MODEL_PATH = Path("models/car_ppo")
RESULTS_PATH = Path("outputs/evaluation_results.csv")
EPISODE_COUNT = 20


def main():
    enviroment = CarNavigationEnv()
    model = PPO.load(MODEL_PATH, device='cpu')
    episode_results = []

    for episode_number in range(EPISODE_COUNT):
        observation, info = enviroment.reset(seed=episode_number)
        episode_steps = 0
        terminated = False 
        truncated = False 

        while not terminated and not truncated:
            action, _state = model.predict(
                observation, deterministic=True 
            )
            observation, reward, terminated, truncated, info = (
                enviroment.step(action)
            )
            episode_steps += 1

        episode_results.append({
            'episode': episode_number + 1,
            'reached_goal': info['reached_goal'],
            'collision': info['collision'],
            'steps': episode_steps,
            'distance_to_goal': round(
                info['distance_to_goal'], 3
            ),
        })

    with RESULTS_PATH.open(
        'w', 
        newline='', 
        encoding='utf-8'
        ) as csv_file:
        column_names = [
            'episode', 'reached_goal', 'collision',
            'steps', 'distance_to_goal'
        ]
        writer = csv.DictWriter(csv_file, fieldnames=column_names)
        writer.writeheader()
        writer.writerows(episode_results)

    success_count = sum(
        result['reached_goal'] for result in episode_results
    )
    collision_count = sum(
        result['collision'] for result in episode_results
    )
    success_rate = success_count / EPISODE_COUNT * 100

    print(f"Goals reached: {success_count}/{EPISODE_COUNT}")
    print(f"Collisions: {collision_count}/{EPISODE_COUNT}")
    print(f"Success rate: {success_rate:.1f}%")
    print(f"Results saved to {RESULTS_PATH}")
    enviroment.close()

if __name__ == '__main__':
    main()