import gymnasium as gym
from stable_baselines3 import PPO
from env.driving_env import DrivingEnv

# Get user input for testing destination
try:
    dest_dist = float(input("Enter destination distance: "))
except Exception:
    dest_dist = 200.0

# Create environment
env = DrivingEnv(render_mode="human", destination_distance=dest_dist)

# Load trained model
model = PPO.load("self_driving_model")

# Reset environment
obs, info = env.reset()

print("Starting simulation... (Close window to stop)")
try:
    while True:
        # AI chooses action
        action, _states = model.predict(obs)

        # Perform action
        obs, reward, done, truncated, info = env.step(action)

        # Render simulation
        env.render()

        if done or truncated:
            reason = info.get('termination_reason', 'Unknown')
            print(f"Episode finished! Reason: {reason}")
            
            import time
            if reason == 'Reached Destination':
                print(f"SUCCESS! The AI successfully navigated {dest_dist} units.")
                print("Simulation Complete.")
                time.sleep(3) # Give user a moment to see the success output on the HUD
                break
                
            time.sleep(2) # Give user a moment to see the crash output on the HUD
            # Reset the environment if it crashed so the car keeps trying
            obs, info = env.reset()
except KeyboardInterrupt:
    pass
finally:
    env.close()