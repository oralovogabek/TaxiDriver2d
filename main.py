import pygame

from settings import WIDTH, HEIGHT, FPS, TITLE
from player import Taxi
from passenger import Passenger
from city import draw_city


pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)

clock = pygame.time.Clock()

font = pygame.font.Font(None, 32)
big_font = pygame.font.Font(None, 48)

taxi = Taxi()
passenger = Passenger()

running = True

passenger_picked = False
destination = None

money = 0

while running:

    # -------------------------
    # EVENTS
    # -------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # P tugmasi - passenger pickup
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_e:

                # Yo'lovchi olish
                if not passenger_picked:

                    distance = taxi.rect.centerx - passenger.rect.centerx
                    distance_y = taxi.rect.centery - passenger.rect.centery

                    distance_squared = (
                        distance * distance +
                        distance_y * distance_y
                    )

                    if distance_squared < 70 * 70:

                        passenger_picked = True
                        passenger.active = False

                        # Destination
                        destination = pygame.Rect(
                            0,
                            0,
                            35,
                            35
                        )

                        destination.center = (
                            850,
                            150
                        )

                # Yo'lovchini yetkazish
                else:

                    if destination:

                        if taxi.rect.colliderect(destination):

                            money += 100

                            passenger_picked = False

                            destination = None

                            passenger.respawn()

    # -------------------------
    # UPDATE
    # -------------------------

    taxi.update()

    # -------------------------
    # DRAW
    # -------------------------

    draw_city(screen)

    # Passenger
    passenger.draw(screen)

    # Destination
    if destination:

        pygame.draw.rect(
            screen,
            (50, 220, 80),
            destination,
            border_radius=8
        )

        text = font.render(
            "DESTINATION",
            True,
            (255, 255, 255)
        )

        screen.blit(
            text,
            (
                destination.x - 20,
                destination.y - 35
            )
        )

    # Taxi
    taxi.draw(screen)

    # -------------------------
    # UI
    # -------------------------

    money_text = font.render(
        f"Money: ${money}",
        True,
        (255, 255, 255)
    )

    screen.blit(
        money_text,
        (20, 20)
    )

    if not passenger_picked:

        instruction = font.render(
            "Find passenger and press E",
            True,
            (255, 255, 255)
        )

    else:

        instruction = font.render(
            "Take passenger to the green destination!",
            True,
            (255, 255, 255)
        )

    screen.blit(
        instruction,
        (20, 55)
    )

    controls = font.render(
        "WASD / Arrow Keys = Drive",
        True,
        (255, 255, 255)
    )

    screen.blit(
        controls,
        (20, HEIGHT - 40)
    )

    pygame.display.flip()

    clock.tick(FPS)


pygame.quit()