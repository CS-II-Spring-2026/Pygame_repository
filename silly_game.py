import pygame
import random

pygame.init()
pygame.mixer.init()

# Screen
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Sound Loop Game")

# Player
player = pygame.image.load("dragon.jpeg")
player = pygame.transform.scale(player, (100, 100))
player_rect = player.get_rect(center=(300, 300))

# Coin
coin = pygame.image.load("coin.png")
coin = pygame.transform.scale(coin, (50, 50))
coin_rect = coin.get_rect(center=(random.randint(50, 550), random.randint(50, 550)))

# Sound
sound = pygame.mixer.Sound("sound.wav")

volume = 1.0
direction = -1  # -1 = going down, +1 = going up

VELOCITY = 10
clock = pygame.time.Clock()

def move_player(keys):
    moved = False

    if keys[pygame.K_LEFT]:
        player_rect.x -= VELOCITY
        moved = True
    if keys[pygame.K_RIGHT]:
        player_rect.x += VELOCITY
        moved = True
    if keys[pygame.K_UP]:
        player_rect.y -= VELOCITY
        moved = True
    if keys[pygame.K_DOWN]:
        player_rect.y += VELOCITY
        moved = True

    return moved


running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    moved = move_player(keys)

    # ONLY play sound when moving
    if moved:
        sound.set_volume(volume)
        sound.play()

    # Coin pickup
    if player_rect.colliderect(coin_rect):

        coin_rect.center = (random.randint(50, 550), random.randint(50, 550))

        # change volume
        volume += direction * 0.1

        # if it hits limits, reverse direction
        if volume <= 0:
            volume = 0
            direction = 1   # start getting louder again

        if volume >= 1:
            volume = 1
            direction = -1  # start getting quieter again

    # Background
    screen.fill((random.randint(0,255), random.randint(0,255), random.randint(0,255)))

    # Draw
    screen.blit(player, player_rect)
    screen.blit(coin, coin_rect)

    pygame.display.update()
    clock.tick(60)

pygame.quit()