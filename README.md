## CNRL
A algorthim written in python that finds a path and reach the destination.
The model is train by train.py file with A* and PPO
The model output will be in the models/ folder, and load it to run the test from there.

## Configs
You can change and expriment with:
TOTAL_TIMESTEPS = 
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

Those are inside the train.py file.

## Python laibarys used
numpy 
gymnasium 
stable-baselines3 
pygame
python 3.11 or newer

## Map
you can create you own map inside the world.py file. as long as it's 14 row, 20 columns = 280 cells

## info
For testing the model was trained on TOTAL_TIMESTEPS = 5_000. to get a better model 
edit the config acording to your liking.

Activate virtual environment before running the training, or any other modules from the project

## AI useage
No AI was used in this project