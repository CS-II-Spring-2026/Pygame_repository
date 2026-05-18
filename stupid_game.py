import pygame, random


pygame.init()


WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Stupid Game!")



BLUE = (0, 0, 255)

fonts = pygame.font.get_fonts()

for font in fonts:
    print(font)

system_font = pygame.font.SysFont('calibri', 64)

system_text = system_font.render("Stupid Game", True, (0,0,255))

system_text_rect = system_text.get_rect()
system_text_rect.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)

FPS = 60
clock = pygame.time.Clock()
clock.tick(FPS)

VELOCITY = 5


crab = pygame.image.load("Crab.png")
crab_rect = crab.get_rect()
crab_rect.topleft = (25, 25)
crab = pygame.transform.scale(crab, (50, 50))

lizard = pygame.image.load("Lizard.png")
lizard_rect = lizard.get_rect()
lizard_rect.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//2)
lizard = pygame.transform.scale(lizard, (50, 50))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

   
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and crab_rect.left > 0:
        crab_rect.x -= VELOCITY
    if keys[pygame.K_RIGHT] and crab_rect.right < WINDOW_WIDTH:
        crab_rect.x += VELOCITY
    if keys[pygame.K_UP] and crab_rect.top > 0:
        crab_rect.y -= VELOCITY
    if keys[pygame.K_DOWN] and crab_rect.bottom < WINDOW_HEIGHT:
        crab_rect.y += VELOCITY

    
    if crab_rect.colliderect(lizard_rect):
        print("HIT")
        lizard_rect.x = random.randint(0, WINDOW_WIDTH - 32)
        lizard_rect.y = random.randint(0, WINDOW_HEIGHT - 32)

   
    display_surface.fill((0, 0, 0))

    
    # pygame.draw.rect(display_surface, (0, 255, 0), crab_rect, 1)
    # pygame.draw.rect(display_surface, (255, 255, 0), lizard_rect, 1)

    
    display_surface.blit(crab, crab_rect)
    display_surface.blit(lizard, lizard_rect)
    display_surface.blit(system_text, system_text_rect)

    
    pygame.display.update()

    sound_1 = pygame.mixer.Sound('sound_1.wav')
    sound_2 = pygame.mixer.Sound('sound_2.wav')
    
    clock.tick(FPS)
    
    sound_1.play()
    pygame.time.delay(2000)
    sound_2.play()
    pygame.time.delay(2000)
    
    clock.tick(FPS)

    
    
    
   


pygame.quit()