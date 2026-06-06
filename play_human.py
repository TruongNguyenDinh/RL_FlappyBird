import pygame

from game.env import FlappyBirdEnv


def main():
    pygame.init()

    env = FlappyBirdEnv()

    screen = pygame.display.set_mode(
        (env.width, env.height)
    )

    pygame.display.set_caption("Flappy Bird Human")

    clock = pygame.time.Clock()

    font = pygame.font.Font(None, 36)

    env.reset()

    running = True

    while running:

        action = 0

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:
                    action = 1

        state, reward, done = env.step(action)

        if done:
            env.reset()

        env.render(screen)

        score_text = font.render(
            f"Score: {env.score}",
            True,
            (255, 255, 255)
        )

        screen.blit(score_text, (10, 10))

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()