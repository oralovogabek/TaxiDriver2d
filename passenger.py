import pygame
import random
from settings import *


class Passenger:

    def __init__(self):

        self.radius = 10

        self.x = random.randint(100, WIDTH - 100)
        self.y = random.randint(100, HEIGHT - 100)

        self.rect = pygame.Rect(
            self.x - 10,
            self.y - 25,
            20,
            35
        )

        self.active = True

    def draw(self, screen):

        if not self.active:
            return

        x = self.rect.centerx
        y = self.rect.centery

        # Shadow
        pygame.draw.ellipse(
            screen,
            (35, 35, 35),
            (x - 12, y + 14, 24, 7)
        )

        # Legs
        pygame.draw.line(
            screen,
            PANTS,
            (x - 4, y + 8),
            (x - 6, y + 18),
            4
        )

        pygame.draw.line(
            screen,
            PANTS,
            (x + 4, y + 8),
            (x + 6, y + 18),
            4
        )

        # Body
        pygame.draw.rect(
            screen,
            SHIRT,
            (x - 8, y - 5, 16, 18),
            border_radius=5
        )

        # Arms
        pygame.draw.line(
            screen,
            SKIN,
            (x - 7, y),
            (x - 12, y + 8),
            4
        )

        pygame.draw.line(
            screen,
            SKIN,
            (x + 7, y),
            (x + 12, y + 8),
            4
        )

        # Head
        pygame.draw.circle(
            screen,
            SKIN,
            (x, y - 12),
            8
        )

        # Hair
        pygame.draw.arc(
            screen,
            (45, 30, 20),
            (x - 8, y - 20, 16, 14),
            3.2,
            6.1,
            4
        )

    def respawn(self):

        self.x = random.randint(100, WIDTH - 100)
        self.y = random.randint(100, HEIGHT - 100)

        self.rect.center = (
            self.x,
            self.y
        )

        self.active = True