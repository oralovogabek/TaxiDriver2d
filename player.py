import pygame
from settings import *


class Taxi:
    def __init__(self):
        self.width = 46
        self.height = 76

        self.rect = pygame.Rect(
            WIDTH // 2,
            HEIGHT // 2,
            self.width,
            self.height
        )

        self.speed = TAXI_SPEED
        self.money = 0

    def update(self):
        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= self.speed

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += self.speed

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= self.speed

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += self.speed

        self.rect.x += dx
        self.rect.y += dy

        self.rect.clamp_ip(
            pygame.Rect(0, 0, WIDTH, HEIGHT)
        )

    def draw(self, screen):

        x = self.rect.x
        y = self.rect.y
        w = self.rect.width
        h = self.rect.height

        # -------------------------
        # SHADOW
        # -------------------------

        shadow = pygame.Rect(
            x + 4,
            y + 5,
            w,
            h
        )

        pygame.draw.rect(
            screen,
            (25, 25, 25),
            shadow,
            border_radius=10
        )

        # -------------------------
        # CAR BODY
        # -------------------------

        body = pygame.Rect(
            x,
            y,
            w,
            h
        )

        pygame.draw.rect(
            screen,
            YELLOW_DARK,
            body,
            border_radius=10
        )

        inner = pygame.Rect(
            x + 3,
            y + 3,
            w - 6,
            h - 6
        )

        pygame.draw.rect(
            screen,
            YELLOW,
            inner,
            border_radius=8
        )

        # -------------------------
        # FRONT WINDOW
        # -------------------------

        front_window = pygame.Rect(
            x + 8,
            y + 8,
            w - 16,
            21
        )

        pygame.draw.rect(
            screen,
            WINDOW,
            front_window,
            border_radius=5
        )

        # Window reflection

        pygame.draw.line(
            screen,
            WINDOW_LIGHT,
            (x + 12, y + 12),
            (x + 30, y + 12),
            2
        )

        # -------------------------
        # REAR WINDOW
        # -------------------------

        rear_window = pygame.Rect(
            x + 8,
            y + 36,
            w - 16,
            17
        )

        pygame.draw.rect(
            screen,
            WINDOW,
            rear_window,
            border_radius=4
        )

        # -------------------------
        # CENTER LINE
        # -------------------------

        pygame.draw.line(
            screen,
            YELLOW_DARK,
            (x + w // 2, y + 55),
            (x + w // 2, y + h - 8),
            2
        )

        # -------------------------
        # HEADLIGHTS
        # -------------------------

        pygame.draw.circle(
            screen,
            (255, 245, 170),
            (x + 9, y + 5),
            4
        )

        pygame.draw.circle(
            screen,
            (255, 245, 170),
            (x + w - 9, y + 5),
            4
        )

        # -------------------------
        # TAIL LIGHTS
        # -------------------------

        pygame.draw.circle(
            screen,
            RED,
            (x + 9, y + h - 6),
            4
        )

        pygame.draw.circle(
            screen,
            RED,
            (x + w - 9, y + h - 6),
            4
        )

        # -------------------------
        # WHEELS
        # -------------------------

        wheel_positions = [
            (x - 3, y + 14),
            (x + w + 3, y + 14),
            (x - 3, y + h - 18),
            (x + w + 3, y + h - 18)
        ]

        for wx, wy in wheel_positions:

            pygame.draw.circle(
                screen,
                BLACK,
                (wx, wy),
                7
            )

            pygame.draw.circle(
                screen,
                (90, 90, 90),
                (wx, wy),
                3
            )

        # -------------------------
        # TAXI SIGN
        # -------------------------

        sign = pygame.Rect(
            x + 12,
            y - 7,
            w - 24,
            8
        )

        pygame.draw.rect(
            screen,
            WHITE,
            sign,
            border_radius=3
        )

        pygame.draw.rect(
            screen,
            YELLOW_DARK,
            sign,
            1,
            border_radius=3
        )