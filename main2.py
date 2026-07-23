import pygame
import sys

# Initialize Pygame
pygame.init()

# Window setup
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Add Sprites")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)   # Player sprite
RED = (255, 0, 0)    # Enemy sprite

# Sprite setup
player = pygame.Rect(100, 200, 60, 60)  # Controlled sprite
enemy = pygame.Rect(400, 200, 80, 80)   # Static sprite

# Clock for frame rate
clock = pygame.time.Clock()

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key controls for player
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5
    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5

    # Fill background
    screen.fill(WHITE)

    # Draw sprites
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, enemy)

    # Update display
    pygame.display.flip()

    # Limit frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit()
