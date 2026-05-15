import pygame
import random

#initialize
pygame.init()

#creating display
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

#fps
FPS = 60
clock = pygame.time.Clock()

VELOCITY = 5

#loadsounds
sound_1 = pygame.mixer.Sound("siu.mp3")
sound_1.set_volume(.9)

#loadimages
Soccer_Ball = pygame.image.load("soccer_ball.png")
Soccer_Ball_rect = Soccer_Ball.get_rect()
Soccer_Ball_rect.topleft = (25, 25)

goal_image = pygame.image.load("goal.png")
goal_rect = goal_image.get_rect()
goal_rect.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)

#colors
GREEN = (0, 255, 0)
DARKGREEN = (10, 50, 10)

#fonts
font = pygame.font.SysFont('calibri', 64)

#text
missed_text = font.render("YOU MISSED", True, GREEN, DARKGREEN)
missed_text_rect = missed_text.get_rect()
missed_text_rect.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 100)

show_missed = False
missed_timer = 0

#main game loop
running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #get kesy
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and Soccer_Ball_rect.left > 0:
        Soccer_Ball_rect.x -= VELOCITY

    if keys[pygame.K_RIGHT] and Soccer_Ball_rect.right < WINDOW_WIDTH:
        Soccer_Ball_rect.x += VELOCITY

    if keys[pygame.K_UP] and Soccer_Ball_rect.top > 0:
        Soccer_Ball_rect.y -= VELOCITY

    if keys[pygame.K_DOWN] and Soccer_Ball_rect.bottom < WINDOW_HEIGHT:
        Soccer_Ball_rect.y += VELOCITY

    #collsions check
    if Soccer_Ball_rect.colliderect(goal_rect):

        print("HIT")

        #playingsound
        sound_1.play()

        #placetext
        show_missed = True
        missed_timer = pygame.time.get_ticks()

        #goal movng 
        goal_rect.x = random.randint(0, WINDOW_WIDTH - goal_rect.width)
        goal_rect.y = random.randint(0, WINDOW_HEIGHT - goal_rect.height)

    #hide tsxt
    if show_missed:
        current_time = pygame.time.get_ticks()

        if current_time - missed_timer > 2000:
            show_missed = False

    #filldisplay
    display_surface.fill((250, 250, 250))

    #images
    display_surface.blit(Soccer_Ball, Soccer_Ball_rect)
    display_surface.blit(goal_image, goal_rect)

    #text
    if show_missed:
        display_surface.blit(missed_text, missed_text_rect)

    # update display
    pygame.display.update()

    clock.tick(FPS)

# end game
pygame.quit()