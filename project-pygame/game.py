"""
My Buildathon 2 project (Pygame)
TODO: change this line to your game's name

Run (terminal inside the project-pygame folder):
    python game.py

This boilerplate already works: a start screen, a player you move with the arrow keys,
and a game-over screen. Fill in the TODOs to turn it into YOUR game.

Game states:  "start"  ->  SPACE  ->  "playing"  ->  (your rule)  ->  "game_over"  ->  SPACE  ->  "playing"
"""

import pygame
import random
import sys

pygame.init()

# Screen setup
WIDTH = 500
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (70, 70, 70)
RED = (255, 0, 0)
GREEN = (0, 180, 0)

# Player car
car_width = 50
car_height = 80
car_x = 225
car_y = 480
car_speed = 6

# Enemy car
enemy_x = random.randint(150, 300)
enemy_y = -100
enemy_speed = 5

score = 0
font = pygame.font.SysFont(None, 35)

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keyboard controls
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and car_x > 110:
        car_x -= car_speed

    if keys[pygame.K_RIGHT] and car_x < 340:
        car_x += car_speed

    # Background
    screen.fill(GREEN)

    # Road
    pygame.draw.rect(screen, GRAY, (100, 0, 300, 600))

    # Road lines
    for y in range(0, 600, 100):
        pygame.draw.rect(screen, WHITE, (245, y, 10, 50))

    # Player car
    pygame.draw.rect(screen, (0, 100, 255),
                     (car_x, car_y, car_width, car_height))

    # Enemy car
    pygame.draw.rect(screen, RED,
                     (enemy_x, enemy_y, 50, 80))

    enemy_y += enemy_speed

    # Enemy reset
    if enemy_y > HEIGHT:
        enemy_y = -100
        enemy_x = random.randint(120, 330)
        score += 1
        enemy_speed += 0.2

    # Collision detection
    player_rect = pygame.Rect(car_x, car_y,
                              car_width, car_height)

    enemy_rect = pygame.Rect(enemy_x, enemy_y,
                             50, 80)

    if player_rect.colliderect(enemy_rect):
        running = False

    # Score
    score_text = font.render(
        "Score: " + str(score), True, WHITE
    )
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)

# Game over
screen.fill(BLACK)
game_over = font.render("GAME OVER", True, RED)
final_score = font.render(
    "Final Score: " + str(score), True, WHITE
)

screen.blit(game_over, (160, 250))
screen.blit(final_score, (150, 300))

pygame.display.update()
pygame.time.wait(2000)

pygame.quit()
sys.exit()
