#Danilo Annoying game Danilo Vulanovic

import pygame
import random

pygame.init()
pygame.mixer.init()

# Sound
coin_sound = pygame.mixer.Sound("49447089-game-start-317318.mp3")

# Screen setup
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Annoying Deer Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

font = pygame.font.SysFont(None, 50)

# Load images
try:
    player_img = pygame.image.load("deer.png")
    player_img = pygame.transform.scale(player_img, (60, 60))
except:
    player_img = None

try:
    corn_img = pygame.image.load("corn.png")
    corn_img = pygame.transform.scale(corn_img, (40, 40))
except:
    corn_img = None

# Player
player = pygame.Rect(100, 100, 60, 60)
speed = 5

# Corn
corn = pygame.Rect(random.randint(0, 760), random.randint(0, 560), 40, 40)

score = 0
controls_flipped = False
flip_timer = pygame.time.get_ticks()

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Flip controls every 3 sec
    if pygame.time.get_ticks() - flip_timer > 3000:
        controls_flipped = not controls_flipped
        flip_timer = pygame.time.get_ticks()

    keys = pygame.key.get_pressed()

    if not controls_flipped:
        if keys[pygame.K_LEFT]:
            player.x -= speed
        if keys[pygame.K_RIGHT]:
            player.x += speed
        if keys[pygame.K_UP]:
            player.y -= speed
        if keys[pygame.K_DOWN]:
            player.y += speed
    else:
        if keys[pygame.K_LEFT]:
            player.x += speed
        if keys[pygame.K_RIGHT]:
            player.x -= speed
        if keys[pygame.K_UP]:
            player.y += speed
        if keys[pygame.K_DOWN]:
            player.y -= speed

    player.x = max(0, min(WIDTH - 60, player.x))
    player.y = max(0, min(HEIGHT - 60, player.y))

    # Collision
    if player.colliderect(corn):
        score += 1
        coin_sound.play()
        corn.x = random.randint(0, 760)
        corn.y = random.randint(0, 560)

    # Draw player
    if player_img:
        screen.blit(player_img, (player.x, player.y))
    else:
        pygame.draw.rect(screen, RED, player)

    # Draw corn
    if corn_img:
        screen.blit(corn_img, (corn.x, corn.y))
    else:
        pygame.draw.rect(screen, GREEN, corn)

    # Score text
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (20, 20))

    # Warning text
    if controls_flipped:
        warning = font.render("FLIPPED!", True, RED)
        screen.blit(warning, (300, 20))

    pygame.display.update()

pygame.quit()