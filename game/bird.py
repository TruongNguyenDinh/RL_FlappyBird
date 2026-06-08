import pygame
from config import *
class Bird:
    def __init__(self):
        self.x = BIRD_X
        self.y = BIRD_Y

        self.width = BIRD_WIDTH
        self.height = BIRD_HEIGHT

        self.velocity = VELOCITY
        self.gravity = GRAVITY
        self.jump_strength = JUMP_STRENGTH

    def jump(self):
        self.velocity = self.jump_strength

    def update(self):
        self.velocity += self.gravity
        self.y += self.velocity
    # A simplified bird implementation used before adding image assets.
    def draw(self, srceen):
        pygame.draw.rect(
            srceen,
            (255,255,0),
            (self.x, self.y, self.width, self.height)
        )

    def get_rect(self):
        return pygame.Rect(
            self.x,
            self.y,
            self.width,
            self.height
        )