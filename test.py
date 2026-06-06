python -c "
from game.env import FlappyBirdEnv
env = FlappyBirdEnv()
state = env.reset()
print('Initial state:', [f'{x:.3f}' for x in state])
print()

total_reward = 0
for i in range(200):
    # Thử không nhảy
    s, r, d = env.step(0)
    total_reward += r
    if i < 10 or i % 20 == 0:
        print(f'step {i:3d}: y={s[0]:.3f} vel={s[1]:.3f} dx={s[2]:.3f} dy={s[3]:.3f} r={r:.3f} done={d}')
    if d:
        print(f'CHẾT tại step {i}, total_reward={total_reward:.3f}')
        break
"