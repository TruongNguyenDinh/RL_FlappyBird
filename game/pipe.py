import pygame
import random
from config import *
class Pipe:
    def __init__(self,x,screen_height):
        self.x = x

        self.width = PIPE_WIDTH
        self.speed = PIPE_SPEED

        self.screen_height = screen_height

        self.gap_size = 180

        self.gap_y = random.randint(150,450)

        self.passed = False

    def update(self):
        self.x -= self.speed
    # A simplified pipe implementation used before adding image assets.
    def draw(self,screen):
        top_height = self.gap_y - self.gap_size // 2

        bottom_y = self.gap_y + self.gap_size // 2

        pygame.draw.rect(
            screen,
            (0,255,0),
            (self.x, 0, self.width, top_height)
        )

        pygame.draw.rect(
            screen,
            (255,255,0),
            (
                self.x,
                bottom_y,
                self.width,
                self.screen_height - bottom_y
            )
        )

    def get_rects(self):

        top_height = self.gap_y - self.gap_size // 2

        bottom_y = self.gap_y + self.gap_size // 2

        top_rect = pygame.Rect(
            self.x,
            0,
            self.width,
            top_height
        )

        bottom_rect = pygame.Rect(
            self.x,
            bottom_y,
            self.width,
            self.screen_height - bottom_y
        )

        return top_rect, bottom_rect
    def off_screen(self):
        return self.x + self.width < 0