
import pygame
import sys

pygame.init()

WIDTH = 960
HEIGHT = 540
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("THE LAST SIGNAL")

clock = pygame.time.Clock()

BLACK = (8, 12, 22)
DARK_BLUE = (15, 25, 42)
BLUE = (40, 160, 220)
WHITE = (230, 240, 255)
GREY = (80, 95, 115)
GREEN = (70, 220, 160)

font = pygame.font.Font(None, 32)
title_font = pygame.font.Font(None, 64)

player = pygame.Rect(100, 390, 32, 48)
player_speed = 5
jump_power = -13
velocity_y = 0
gravity = 0.6
on_ground = False

ground = pygame.Rect(0, 460, WIDTH, 80)

running = True
show_message = True

def draw_text(text, font, colour, x, y):
    image = font.render(text, True, colour)
    screen.blit(image, (x, y))

while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_SPACE and on_ground:
                velocity_y = jump_power
                on_ground = False

            if event.key == pygame.K_e:
                show_message = not show_message

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player.x -= player_speed

    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player.x += player_speed

    player.x = max(0, min(player.x, WIDTH - player.width))

    velocity_y += gravity
    player.y += velocity_y

    if player.colliderect(ground):
        player.bottom = ground.top
        velocity_y = 0
        on_ground = True

    screen.fill(BLACK)

    pygame.draw.rect(screen, DARK_BLUE, (0, 250, 180, 210))
    pygame.draw.rect(screen, DARK_BLUE, (230, 200, 180, 260))
    pygame.draw.rect(screen, DARK_BLUE, (480, 240, 180, 220))
    pygame.draw.rect(screen, DARK_BLUE, (740, 190, 220, 270))

    for x in range(30, WIDTH, 100):
        pygame.draw.rect(screen, BLUE, (x, 300, 8, 8))

    pygame.draw.rect(screen, GREY, ground)
    pygame.draw.line(screen, BLUE, (0, 460), (WIDTH, 460), 3)

    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, WHITE, (player.x + 19, player.y + 10, 7, 7))

    draw_text("THE LAST SIGNAL", title_font, WHITE, 25, 25)
    draw_text("A mysterious facility awaits...", font, GREEN, 28, 100)

    if show_message:
        draw_text("A / D or ARROWS - MOVE", font, WHITE, 25, 490)
        draw_text("SPACE - JUMP", font, WHITE, 360, 490)
        draw_text("E - HIDE MESSAGE", font, WHITE, 590, 490)

    pygame.display.flip()

pygame.quit()
sys.exit()
