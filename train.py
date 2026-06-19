from stable_baselines3 import PPO
from env.driving_env import DrivingEnv

import sys

# Get user input for training destination
try:
    dest_dist = float(input("Enter destination distance for training (e.g., 200): "))
except Exception:
    dest_dist = 200.0

# Create environment
env = DrivingEnv(destination_distance=dest_dist)

# Create PPO model
model = PPO(
    "MlpPolicy",
    env,
    verbose=1
)

# Train the model
model.learn(total_timesteps=60000)

# Save the trained model
model.save("self_driving_model")

print("Training completed and model saved!")