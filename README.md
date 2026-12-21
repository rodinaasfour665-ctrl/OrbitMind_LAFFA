# OrbitMind AI · LAFFA

**Autonomous Satellite Mission Planning with Reinforcement Learning**

![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![Three.js](https://img.shields.io/badge/Three.js-3D%20Simulation-111827?logo=three.js&logoColor=white)
![Reinforcement Learning](https://img.shields.io/badge/AI-Reinforcement%20Learning-BA9254)

![LAFFA main menu — live satellite mission interface](docs/gui-preview.webp)

## Overview

OrbitMind AI is an interactive space simulation where a satellite learns to manage energy, capture observations, transmit data, and complete time-sensitive missions. Trained reinforcement learning agents make autonomous decisions under limited battery capacity, cloud cover, communication outages, and emergency requests.


## System Architecture

![OrbitMind AI system architecture](docs/system-architecturediagram.png)

This diagram shows how the Mission Control UI, FastAPI backend, RL agents, training modules, and the satellite mission simulation environment are connected.

## Intelligence & Features

| Controller | Method |
| --- | --- |
| Q-Learning | Off-policy temporal-difference learning |
| SARSA | On-policy temporal-difference learning |
| Expected SARSA | Expected action-value updates |
| Ensemble | Majority voting across the three trained agents |

- **Launch Mission:** cinematic 3D satellite simulation with live telemetry and decision tracking.
- **AI Challenge:** interactive 2D environment with configurable scenarios and disturbances.
- **Compare Agents:** side-by-side policy evaluation and performance metrics.
- **Online RL:** live, session-local Q-value updates.
- **Adaptive Environment:** automatic, state-dependent environmental challenges.

## How to Run

**Requirements:** Python 3.12 and a modern browser.

1. Clone or download this repository.
2. Open CMD in the project root (the folder containing `run_gui.py`).
3. Run:

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install -r Source_Code/GUI/requirements.txt
python run_gui.py
```

4. Open [http://127.0.0.1:8765](http://127.0.0.1:8765) in your browser.

Saved models are included, so **no retraining is required**.

## Project Structure

```text
Source_Code/
├── Environment/
├── RL_Algorithms/
├── Ensemble/
└── GUI/
Trained_Models/
Bonus/
results/
run_gui.py
```

**Built with:** Python · FastAPI · Uvicorn · JavaScript · Three.js

**Team:** Rodina Sabry · Tasneem Ahmed · Fatma Elzhraa Ashraf · Marihan Gamal
