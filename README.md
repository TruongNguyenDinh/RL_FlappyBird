# Flappy Bird Reinforcement Learning

A Flappy Bird game implemented in Python using Pygame and trained with Deep Q-Network (DQN).

## Features

* Custom Flappy Bird environment
* Reinforcement Learning with DQN
* Model checkpoint saving/loading
* Real-time visualization using Pygame

## Installation

```bash
git clone https://github.com/TruongNguyenDinh/RL_FlappyBird
cd FlappyBird

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Training

```bash
python train.py
```

## Play with trained model

```bash
python play.py
```

## Project Structure

* game/: game environment
* agent/: RL algorithms
* model/: saved models
* doc/: project documentation

## Results

The agent learns to pass pipes and maximize survival time using Deep Q-Learning.
