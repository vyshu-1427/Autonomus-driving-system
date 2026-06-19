# 🚗 Autonomous Driving Simulation with Reinforcement Learning

A fully simulated autonomous driving system where an AI-controlled vehicle learns to safely navigate through traffic, avoid obstacles, and reach a user-defined destination using Reinforcement Learning (PPO algorithm) and a simulated LiDAR sensor system.

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Installation](#-installation)
- [How to Run](#-how-to-run)
- [Observation Space](#-observation-space)
- [Action Space](#-action-space)
- [Reward System](#-reward-system)
- [HUD Display](#-hud-display)
- [ADAS System](#-adas-system)
- [Expected Output](#-expected-output)

---

## 🧠 Project Overview

This project simulates a self-driving car in a **top-down 2D road environment**. The AI agent is trained using the **Proximal Policy Optimization (PPO)** algorithm to learn optimal driving behavior from scratch through trial and error.

The car starts at a **source position** and must navigate through random moving traffic to reach a **user-defined destination**. It uses a **simulated LiDAR sensor** to perceive its surroundings and make decisions.

---

## 🛠 Technologies Used

| Technology | Purpose |
|---|---|
| **Python** | Core programming language |
| **Gymnasium** | Reinforcement learning environment framework |
| **Stable-Baselines3** | PPO algorithm implementation for AI training |
| **NumPy** | Numerical operations and sensor data processing |
| **Pygame** | Real-time 2D simulation rendering and visualization |
| **Simulated LiDAR** | Obstacle detection via virtual ray casting |

---

## 📁 Project Structure

```
driving system/
│
├── env/
│   └── driving_env.py       # Custom Gymnasium RL environment
│
├── sensors/
│   └── lidar_sensor.py      # LiDAR simulation module (ray casting)
│
├── images/
│   ├── car.png              # AI car sprite image
│   └── obstacle_car.png     # Traffic vehicle sprite image
│
├── train.py                 # PPO training script
├── test.py                  # Simulation testing and visualization
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

---

## ✨ Features

### 🎯 User-Defined Destination
Before the simulation starts, the user enters the destination distance manually:
```
Enter destination distance: 200
```
The AI must navigate this exact distance while avoiding all obstacles.

### 🛣️ Continuous Road Simulation
- Road scrolls downward creating the illusion of forward movement
- Lane markings animate in real time
- A visible **green checkered finish line** appears as the destination approaches

### 🚦 Dynamic Traffic Vehicles
- Obstacle vehicles spawn randomly across 3 lanes
- Each traffic vehicle moves at a random speed (slower than the AI car)
- Vehicles despawn off-screen and new ones continuously spawn
- Successfully overtaking a vehicle earns **+5 points**

### 📡 Simulated LiDAR Sensor
- Emits **9 virtual rays** in a 180° arc around the car
- Each ray detects the closest obstacle or road boundary
- Returns distances used as observations for the RL model
- **Green rays** drawn on screen show live LiDAR readings

### 🎨 Dynamic Vehicle Color System
| Color | Meaning | Nearest Obstacle Distance |
|---|---|---|
| 🟢 **Green** | Safe | > 3.0 units |
| 🟡 **Yellow** | Caution | 1.0 – 3.0 units |
| 🔴 **Red** | Danger | < 1.0 units |

### 🦺 Automatic Emergency Braking (ADAS)
| Situation | Car Speed |
|---|---|
| Clear road ahead | Normal speed (~45 km/h) |
| Obstacle within 3 units | 50% speed reduction |
| Obstacle within 1 unit | 90% braking (near stop) |

### 📊 Real-Time HUD Overlay
```
Speed:     45 km/h
Distance:  320 m
Score:     150
Steps:     200/500
```

### 💥 Event Notifications (Center Screen)
- **⚠ COLLISION DETECTED** — shown for 2 seconds on crash
- **🎉 GOAL REACHED** — shown for 3 seconds on success

---

## ⚙️ How It Works

### Training Phase (`train.py`)
1. The RL environment resets with a fresh road and random traffic
2. The AI observes LiDAR sensor readings (9 distance values)
3. The PPO algorithm selects an action (Forward / Left / Right)
4. The environment updates and returns a reward signal
5. After enough episodes, PPO updates the AI's policy network
6. This repeats for **60,000 timesteps**
7. The trained model is saved as `self_driving_model.zip`

### Testing Phase (`test.py`)
1. The saved model is loaded
2. The user enters the destination distance
3. The AI uses its learned policy to drive through traffic
4. The Pygame window renders the simulation in real time
5. The simulation ends when the AI reaches the goal or crashes

---

## 💾 Installation

### Step 1: Clone or Download the Project
Place the project folder on your machine.

### Step 2: Install Dependencies
Open a terminal in the project directory and run:
```bash
pip install gymnasium stable-baselines3 numpy pygame
```

### Step 3: Verify Images Exist
Make sure `images/car.png` and `images/obstacle_car.png` exist.
If not, the simulator will automatically use colored rectangles as fallback sprites.

---

## ▶️ How to Run

### Step 1: Train the AI Model
```bash
py train.py
```
- You will be prompted to enter a destination distance for training (e.g., `200`)
- Training runs for **60,000 timesteps** and saves `self_driving_model.zip`
- You will see live progress in the terminal

### Step 2: Test the Simulation
```bash
py test.py
```
- You will be prompted to enter the destination distance (e.g., `200`)
- A **Pygame window opens** showing the live simulation
- Watch the AI navigate traffic, brake automatically, and reach the goal!

> **Tip:** Run `train.py` before `test.py` to ensure a freshly trained model exists.

---

## 👁️ Observation Space

The AI receives **9 LiDAR distance readings** as input at every step:

```python
observation = [d1, d2, d3, d4, d5, d6, d7, d8, d9]
# Example: [3.2, 2.1, 1.7, 4.5, 3.0, 19.9, 5.4, 18.2, 20.0]
```

Each value represents the distance (in world units, max 20.0) to the nearest obstacle in that ray direction.

---

## 🕹️ Action Space

The AI can choose from 3 discrete actions each step:

| Action | Description |
|---|---|
| `0` | Keep straight (move forward in current lane) |
| `1` | Move Left (change to left lane) |
| `2` | Move Right (change to right lane) |

---

## 🏆 Reward System

| Event | Reward |
|---|---|
| Safe driving step | **+1** |
| Successfully overtake an obstacle | **+5** |
| Collision with obstacle | **-50** |
| Leaving the road | **-50** |
| Reaching the destination | **+100** |
| Timeout (500 steps exceeded) | Episode ends, no bonus |

---

## 🖥️ HUD Display

The top-left corner shows a live dark-panel overlay:

```
Speed:     XX km/h     ← Derived from car's internal speed
Distance:  XXX m       ← Total meters driven this episode
Score:     XXX         ← Cumulative reward this episode
Steps:     XXX/500     ← Current step / maximum steps
```

---

## 🦺 ADAS System

The **Advanced Driver Assistance System** continuously monitors the closest obstacle directly ahead in the car's current lane.

```
Obstacle > 3 units away  →  Full speed  → 🟢 Green car
Obstacle 1–3 units away  →  Half speed  → 🟡 Yellow car
Obstacle < 1 unit away   →  Near stop   → 🔴 Red car
```

When the obstacle clears, the car smoothly accelerates back to cruise speed.

---

## 📈 Expected Output

**Terminal Output (train.py):**
```
Enter destination distance for training (e.g., 200): 200
Training started...
| ep_rew_mean  | 13.1  |
| ep_rew_mean  | 42.6  |
Training completed and model saved!
```

**Terminal Output (test.py):**
```
Enter destination distance: 200
Starting simulation... (Close window to stop)
Episode finished! Reason: Collision with Obstacle
Episode finished! Reason: Reached Destination
SUCCESS! The AI successfully navigated 200.0 units.
Simulation Complete.
```

**Visual Window:**
- Top-down scrolling road with 3 lanes
- AI car sprite changing color (Green → Yellow → Red)
- Traffic vehicles with green LiDAR rays
- Checkered green finish line approaching in the distance
- Live HUD overlay in the top-left corner
- Center-screen messages on crash or success

---

## 📌 Notes

- **Re-train the model** if you significantly change the destination distance or reward values.
- Training only takes ~30 seconds on most modern machines.
- The AI improves with more timesteps — try increasing `total_timesteps` in `train.py` for better performance.
- The simulation runs at **60 FPS** for smooth visualization.

---

*Built with Python, Gymnasium, Stable-Baselines3, and Pygame.*
