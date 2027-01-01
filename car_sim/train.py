from pathlib import Path 
from stable_baselines3 import PPO
from stable_baselines3.common.monitor import Monitor 
from car_sim.enviroment import CarNavigationEnv

MODEL_FOLDER = Path('models')
MODEL_PATH = MODEL_FOLDER / 'car_ppo'
TOTAL_TIMESTEPS = 5_000 # change it to much bigger number like 5000000000000, just kidding. 50,000 if posible


def main():
    enviroment = Monitor(CarNavigationEnv())

    model = PPO(
        policy='MlpPolicy',
        env=enviroment,
        learning_rate=3e-4,
        n_steps=1024,
        batch_size=64,
        gamma=0.99,
        policy_kwargs={'net_arch':[64, 64]},
        verbose=1,
        seed=7,
        device='cpu',
    )

    model.learn(total_timesteps=TOTAL_TIMESTEPS)
    model.save(MODEL_PATH)

    enviroment.close()
    print(f"Model saved to {MODEL_PATH}.zip")


if __name__ == '__main__':
    main()