import pygame
import random

from settings import *


def draw_building(screen, rect, color):

    # Shadow
    shadow = rect.move(6, 6)

    pygame.draw.rect(
        screen,
        (50, 75, 45),
        shadow,
        border_radius=4
    )

    # Building
    pygame.draw.rect(
        screen,
        color,
        rect,
        border_radius=4
    )

    # Roof
    pygame.draw.line(
        screen,
        (80, 80, 80),
        rect.topleft,
        rect.topright,
        3
    )

    # Windows
    window_color = (75, 125, 145)

    for wx in range(rect.x + 15, rect.right - 10, 25):

        for wy in range(rect.y + 18, rect.bottom - 10, 28):

            window = pygame.Rect(
                wx,
                wy,
                10,
                14
            )

            pygame.draw.rect(
                screen,
                window_color,
                window
            )

            pygame.draw.line(
                screen,
                (100, 100, 100),
                (wx + 5, wy),
                (wx + 5, wy + 14),
                1
            )


def draw_tree(screen, x, y):

    # Shadow
    pygame.draw.ellipse(
        screen,
        (45, 90, 45),
        (x - 20, y + 10, 40, 12)
    )

    # Trunk
    pygame.draw.rect(
        screen,
        (105, 70, 40),
        (x - 5, y - 5, 10, 25)
    )

    # Leaves
    pygame.draw.circle(
        screen,
        (35, 105, 50),
        (x, y - 15),
        19
    )

    pygame.draw.circle(
        screen,
        (45, 125, 55),
        (x - 10, y - 8),
        13
    )

    pygame.draw.circle(
        screen,
        (45, 125, 55),
        (x + 10, y - 8),
        13
    )


def draw_road(screen, rect):

    # Sidewalk
    sidewalk = rect.inflate(16, 16)

    pygame.draw.rect(
        screen,
        SIDEWALK_DARK,
        sidewalk
    )

    pygame.draw.rect(
        screen,
        SIDEWALK,
        rect
    )

    # Asphalt
    asphalt = rect.inflate(-10, -10)

    pygame.draw.rect(
        screen,
        ROAD,
        asphalt
    )

    # Road texture
    for i in range(12):

        x = random.randint(
            asphalt.left,
            asphalt.right
        )

        y = random.randint(
            asphalt.top,
            asphalt.bottom
        )

        pygame.draw.circle(
            screen,
            ROAD_LIGHT,
            (x, y),
            1
        )


def draw_city(screen):

    screen.fill(GRASS)

    # -------------------------
    # ROADS
    # -------------------------

    horizontal_roads = [
        pygame.Rect(0, 100, WIDTH, 100),
        pygame.Rect(0, 300, WIDTH, 100),
        pygame.Rect(0, 500, WIDTH, 100)
    ]

    vertical_roads = [
        pygame.Rect(150, 0, 100, HEIGHT),
        pygame.Rect(450, 0, 100, HEIGHT),
        pygame.Rect(750, 0, 100, HEIGHT)
    ]

    for road in horizontal_roads:
        draw_road(screen, road)

    for road in vertical_roads:
        draw_road(screen, road)

    # -------------------------
    # ROAD MARKINGS
    # -------------------------

    for y in [150, 350, 550]:

        for x in range(10, WIDTH, 70):

            pygame.draw.rect(
                screen,
                LINE,
                (x, y - 2, 35, 4)
            )

    for x in [200, 500, 800]:

        for y in range(10, HEIGHT, 70):

            pygame.draw.rect(
                screen,
                LINE,
                (x - 2, y, 4, 35)
            )

    # -------------------------
    # BUILDINGS
    # -------------------------

    buildings = [
        (pygame.Rect(25, 20, 90, 65), (170, 120, 95)),
        (pygame.Rect(270, 20, 140, 65), (150, 160, 170)),
        (pygame.Rect(570, 20, 140, 65), (180, 135, 90)),
        (pygame.Rect(870, 20, 100, 65), (150, 120, 160)),

        (pygame.Rect(25, 220, 90, 60), (155, 145, 110)),
        (pygame.Rect(270, 220, 140, 60), (175, 125, 110)),
        (pygame.Rect(570, 220, 140, 60), (130, 155, 165)),
        (pygame.Rect(870, 220, 100, 60), (180, 145, 110)),

        (pygame.Rect(25, 420, 90, 60), (135, 155, 135)),
        (pygame.Rect(270, 420, 140, 60), (170, 140, 110)),
        (pygame.Rect(570, 420, 140, 60), (145, 130, 165)),
        (pygame.Rect(870, 420, 100, 60), (180, 150, 100)),

        (pygame.Rect(25, 620, 90, 60), (160, 130, 100)),
        (pygame.Rect(270, 620, 140, 60), (145, 160, 150)),
        (pygame.Rect(570, 620, 140, 60), (175, 135, 110)),
        (pygame.Rect(870, 620, 100, 60), (140, 145, 170))
    ]

    for rect, color in buildings:
        draw_building(screen, rect, color)

    # -------------------------
    # TREES
    # -------------------------

    trees = [
        (125, 45),
        (425, 45),
        (725, 45),

        (125, 245),
        (425, 245),
        (725, 245),

        (125, 445),
        (425, 445),
        (725, 445),

        (125, 645),
        (425, 645),
        (725, 645)
    ]

    for x, y in trees:
        draw_tree(screen, x, y)