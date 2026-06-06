import pygame

from game.env import FlappyBirdEnv
from rl.dqn import DQNAgent


MODEL_PATH = "model/dqn_flappy_best.pth"


def main():
    print("B")
    agent = DQNAgent()
    print("Loading model...")
    print("C")
    agent.load(MODEL_PATH)
    print("Model loaded!")
    agent.epsilon = 0.0

    pygame.init()

    print("A")
    env = FlappyBirdEnv()

    screen = pygame.display.set_mode(
        (env.width, env.height)
    )

    pygame.display.set_caption(
        "Flappy Bird AI"
    )
    clock = pygame.time.Clock()
    
    print("D")
    state = env.reset()

    running = True
    print("E")
    while running:

        clock.tick(60)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

        action = agent.act(state)

        next_state, reward, done = env.step(
            action
        )

        state = next_state

        env.render(screen)

        pygame.display.flip()

        if done:

            print(
                f"Game Over | Score = {env.score}"
            )

            pygame.time.wait(500)

            state = env.reset()

    pygame.quit()


if __name__ == "__main__":
    main()