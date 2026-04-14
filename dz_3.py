import pygame
import random
import math

pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()


player_img = pygame.image.load("images\\n1234.png")
player_img = pygame.transform.scale(player_img, (75, 75))
player_pos = pygame.Vector2(400, 500)
player_angle = 0
player_rotated = player_img

money_img = pygame.image.load("images\\money.png")
money_img = pygame.transform.scale(money_img, (30, 30))

enemy_img = pygame.image.load("images\\enemy.png")
enemy_img = pygame.transform.scale(enemy_img, (70, 70))

background_img = pygame.image.load("images\\background.jpg")
background_img = pygame.transform.scale(background_img, (800, 800))

score = 0
running = True

coins = []
for i in range(5):
    coin = pygame.Vector2(random.randint(20, 780), random.randint(20, 780))
    coins.append(coin)

enemy_pos = pygame.Vector2(400, 100)

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    move_x = 0
    move_y = 0

    if keys[pygame.K_a]:
        move_x = -300
        player_angle = 180
    if keys[pygame.K_d]:
        move_x = 300
        player_angle = 0
    if keys[pygame.K_w]:
        move_y = -300
        player_angle = 90
    if keys[pygame.K_s]:
        move_y = 300
        player_angle = 270

    if move_x != 0 and move_y != 0:
        move_x = move_x * 0.707
        move_y = move_y * 0.707
        if move_x > 0 and move_y < 0:
            player_angle = 45
        elif move_x > 0 and move_y > 0:
            player_angle = 315
        elif move_x < 0 and move_y < 0:
            player_angle = 135
        elif move_x < 0 and move_y > 0:
            player_angle = 225

    player_pos.x += move_x * dt
    player_pos.y += move_y * dt
    player_rotated = pygame.transform.rotate(player_img, -player_angle)

    player_pos.x = max(20, min(780, player_pos.x))
    player_pos.y = max(20, min(780, player_pos.y))

    enemy_direction = player_pos - enemy_pos
    if enemy_direction.length() > 0:
        enemy_direction.normalize_ip()
        enemy_pos += enemy_direction * 200 * dt

    for coin in coins[:]:
        if (player_pos - coin).length() < 30:
            coins.remove(coin)
            score += 1
            coins.append(pygame.Vector2(random.randint(20, 780), random.randint(20, 780)))

    if (player_pos - enemy_pos).length() < 40:
        running = False

    screen.blit(background_img, (0, 0))

    for coin in coins:
        screen.blit(money_img, (int(coin.x) - 15, int(coin.y) - 15))

    rotated_rect = player_rotated.get_rect(center=(player_pos.x, player_pos.y))
    screen.blit(player_rotated, rotated_rect)
    screen.blit(enemy_img, (int(enemy_pos.x) - 35, int(enemy_pos.y) - 35))

    pygame.display.flip()

pygame.quit()