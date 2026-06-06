from game.env import FlappyBirdEnv
from rl.dqn import DQNAgent
from rl.replay_buffer import ReplayBuffer
import numpy as np

EPISODES = 3000              # Tăng lên — dừng sớm nếu score tốt
BATCH_SIZE = 128
BUFFER_SIZE = 50000
INITIAL_REPLAY_SIZE = 500
TRAIN_PER_STEP = 1           # Train 2 batch mỗi step khi buffer đủ
SAVE_PATH = "model/dqn_flappy.pth"
BEST_SCORE = 0               # Theo dõi best để save riêng

def main():
    global BEST_SCORE
    env = FlappyBirdEnv()
    agent = DQNAgent()
    buffer = ReplayBuffer(BUFFER_SIZE)

    print("--- BẮT ĐẦU TRAINING ---")

    for episode in range(EPISODES):
        state = env.reset()
        total_reward = 0
        done = False
        episode_losses = []

        while not done:
            action = agent.act(state)
            next_state, reward, done = env.step(action)
            buffer.push(state, action, reward, next_state, done)
            state = next_state
            total_reward += reward

            if len(buffer) >= INITIAL_REPLAY_SIZE:
                for _ in range(TRAIN_PER_STEP):   # Train nhiều lần/step
                    batch = buffer.sample(BATCH_SIZE)
                    loss = agent.train_step(batch)
                    if loss is not None:
                        episode_losses.append(float(loss))

        # Decay epsilon mỗi episode — KHÔNG update target ở đây nữa
        # (đã được quản lý bên trong train_step theo step count)
        agent.decay_epsilon()

        avg_loss = np.mean(episode_losses) if episode_losses else 0.0

        print(
            f"Episode: {episode + 1:4d} | "
            f"Score: {env.score:2d} | "
            f"Reward: {total_reward:7.2f} | "
            f"Avg Loss: {avg_loss:6.10f} | "
            f"Epsilon: {agent.epsilon:.4f}"
        )

        # Lưu checkpoint định kỳ
        if (episode + 1) % 100 == 0:
            agent.save(SAVE_PATH)
            print(f"--> Checkpoint episode {episode + 1}")

        # Lưu riêng model tốt nhất theo score — quan trọng hơn checkpoint
        if env.score > BEST_SCORE:
            BEST_SCORE = env.score
            agent.save("model/dqn_flappy_best.pth")
            print(f"    *** Best model mới: score = {BEST_SCORE} ***")

    agent.save(SAVE_PATH)
    print(f"Training xong. Best score đạt được: {BEST_SCORE}")

if __name__ == "__main__":
    main()