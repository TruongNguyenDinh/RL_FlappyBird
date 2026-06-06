import pygame

class Bird:
    def __init__(self):
        self.x = 100
        self.y = 300

        self.width = 40
        self.height = 30

        self.velocity = 0
        self.gravity = 0.5 
        self.jump_strength = -8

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