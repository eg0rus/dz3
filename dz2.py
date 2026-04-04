import pygame
import random

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
player = pygame.Vector2(400, 500)
enemy = pygame.Vector2(400, 100)
running = True
score = 0
coins = []
for i in range(5):
    coin = pygame.Vector2(random.randint(20, 780), random.randint(20, 580))
    coins.append(coin)

while running:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]: player.x -= 300 * dt
    if keys[pygame.K_w]: player.y -= 300 * dt
    if keys[pygame.K_d]: player.x += 300 * dt
    if keys[pygame.K_s]: player.y += 300 * dt
    direction = player - enemy
    if direction.length() > 0:
        direction.normalize_ip()
        enemy += direction * 200 * dt
    player.x = max(20, min(780, player.x))
    player.y = max(20, min(580, player.y))
    enemy.x = max(20, min(780, enemy.x))
    enemy.y = max(20, min(580, enemy.y))
    for coin in coins[:]:
        if (player - coin).length() < 30:
            coins.remove(coin)
            score += 1
            new_coin = pygame.Vector2(random.randint(20, 780), random.randint(20, 580))
            coins.append(new_coin)
            print(score)
    if (player - enemy).length() < 40:
        running = False
    screen.fill((0, 0, 0))
    for coin in coins:
        pygame.draw.circle(screen, (255, 215, 0), (int(coin.x), int(coin.y)), 15)
    pygame.draw.circle(screen, (0, 255, 0), (int(player.x), int(player.y)), 20)
    pygame.draw.circle(screen, (255, 0, 0), (int(enemy.x), int(enemy.y)), 20)
    pygame.display.flip()
pygame.quit()