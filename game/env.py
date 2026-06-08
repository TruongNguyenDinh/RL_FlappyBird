from game.bird import Bird
from game.pipe import Pipe
from config import *
import pygame


class FlappyBirdEnv:
    def __init__(self):
        self.width = SCREEN_WIDTH
        self.height = SCREEN_HEIGHT
        self.pipe_spacing = PIPE_SPACING
        self.reset()

    def reset(self):
        self.bird = Bird()
        self.pipes = [Pipe(self.width, self.height)]
        self.score = 0
        self.done = False
        return self.get_state()

    def _get_next_pipe(self):
        for pipe in self.pipes:
            if pipe.x + pipe.width > self.bird.x:
                return pipe
        return self.pipes[0]

    def get_state(self):
        pipe = self._get_next_pipe()
        dx = (pipe.x - self.bird.x) / self.width
        dy = (pipe.gap_y - self.bird.y) / self.height
        pipe_top    = (pipe.gap_y - pipe.gap_size/2 - self.bird.y) / self.height
        pipe_bottom = (pipe.gap_y + pipe.gap_size/2 - self.bird.y) / self.height

        return [
            self.bird.y / self.height,
            self.bird.velocity / 10,
            dx,
            dy,
            pipe_top,
            pipe_bottom,
        ] # 6 INPUTS


    def step(self, action):
        if action == 1:
            self.bird.jump()

        self.bird.update()
        for pipe in self.pipes:
            pipe.update()

        if self.pipes[-1].x < self.width - self.pipe_spacing:
            self.pipes.append(Pipe(self.width, self.height))
        self.pipes = [p for p in self.pipes if not p.off_screen()]

        pipe = self._get_next_pipe()
        error = (pipe.gap_y - self.bird.y) / self.height

        reward = 0.1

        bird_rect = self.bird.get_rect()
        top, bottom = pipe.get_rects()

        for p in self.pipes:
            if p.x + p.width < self.bird.x and not p.passed:
                p.passed = True
                self.score += 1
                reward += 1.0

        crashed = (
            bird_rect.colliderect(top) or
            bird_rect.colliderect(bottom) or
            self.bird.y < 0 or
            self.bird.y + self.bird.height > self.height
        )
        if crashed:
            self.done = True
            reward = -1.0

        return self.get_state(), reward, self.done

    def render(self, screen):
        screen.fill((0, 0, 0))

        self.bird.draw(screen)

        for pipe in self.pipes:
            pipe.draw(screen)

        font = pygame.font.SysFont(None, 36)
        text = font.render(f"Score: {self.score}", True, (255, 255, 255))
        screen.blit(text, (20, 20))