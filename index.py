import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Movement")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Sprite dimensions
sprite_width, sprite_height = 50, 50

# Sprite positions
red_rect = pygame.Rect(100, 100, sprite_width, sprite_height)
blue_rect = pygame.Rect(300, 300, sprite_width, sprite_height)

# Movement speed
speed = 5

# Main game loop
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key press handling
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        red_rect.x -= speed
    if keys[pygame.K_RIGHT]:
        red_rect.x += speed
    if keys[pygame.K_UP]:
        red_rect.y -= speed
    if keys[pygame.K_DOWN]:
        red_rect.y += speed

    # Draw sprites
    pygame.draw.rect(screen, RED, red_rect)
    pygame.draw.rect(screen, BLUE, blue_rect)

    pygame.display.flip()
    pygame.time.Clock().tick(60)

pygame.quit()
sys.exit()