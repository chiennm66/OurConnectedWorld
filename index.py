import pygame
import sys

pygame.init()

# Tạo cửa sổ
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My First Game")

clock = pygame.time.Clock()
FPS = 60

BG_COLOR = (40, 0, 60)

running = True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BG_COLOR)

    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()
sys.exit()