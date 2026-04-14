import pygame
import random

pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()

# Непроходимые препятствия с коллизией и спрайтами
player_img = pygame.image.load("images\\n1234.png")
player_img = pygame.transform.scale(player_img, (75, 75))
player_pos = pygame.Vector2(400, 500)
player_angle = 0
player_rotated = player_img

coin_img = pygame.image.load("images\\money.png")
coin_img = pygame.transform.scale(coin_img, (30, 30))

enemy_img = pygame.image.load("images\\enemy.png")
enemy_img = pygame.transform.scale(enemy_img, (70, 70))

wall_img = pygame.image.load("images\\wall.png")
wall_img = pygame.transform.scale(wall_img, (50, 50))

background_img = pygame.image.load("images\\background.jpg")
background_img = pygame.transform.scale(background_img, (800, 800))


class Wall:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.rect = pygame.Rect(x - 25, y - 25, 50, 50)

    def draw(self, screen):
        screen.blit(wall_img, (self.x - 25, self.y - 25))

    def get_rect(self):
        return self.rect


score = 0
running = True

walls = []
for i in range(5):
    wall_x = random.randint(50, 750)
    wall_y = random.randint(50, 750)
    walls.append(Wall(wall_x, wall_y))

coins = []
for i in range(5):
    coin = pygame.Vector2(random.randint(20, 780), random.randint(20, 780))
    coins.append(coin)

enemy_pos = pygame.Vector2(400, 100)


def check_collision_with_walls(pos, rect):
    for wall in walls:
        if rect.colliderect(wall.get_rect()):
            return True
    return False


while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    move_x = 0
    move_y = 0
    new_pos = pygame.Vector2(player_pos.x, player_pos.y)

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

    new_pos.x += move_x * dt
    new_pos.y += move_y * dt

    temp_rect = pygame.Rect(new_pos.x - 37, new_pos.y - 37, 75, 75)

    if not check_collision_with_walls(new_pos, temp_rect):
        player_pos = new_pos

    player_rotated = pygame.transform.rotate(player_img, -player_angle)

    enemy_direction = player_pos - enemy_pos
    if enemy_direction.length() > 0:
        enemy_direction.normalize_ip()
        new_enemy_pos = enemy_pos + enemy_direction * 200 * dt
        enemy_rect = pygame.Rect(new_enemy_pos.x - 35, new_enemy_pos.y - 35, 70, 70)
        collision = False
        for wall in walls:
            if enemy_rect.colliderect(wall.get_rect()):
                collision = True
                break
        if not collision:
            enemy_pos = new_enemy_pos

    for coin in coins[:]:
        if (player_pos - coin).length() < 30:
            coins.remove(coin)
            score += 1
            coins.append(pygame.Vector2(random.randint(20, 780), random.randint(20, 780)))

    if (player_pos - enemy_pos).length() < 40:
        running = False

    screen.blit(background_img, (0, 0))

    for wall in walls:
        wall.draw(screen)

    for coin in coins:
        screen.blit(coin_img, (int(coin.x) - 15, int(coin.y) - 15))

    rotated_rect = player_rotated.get_rect(center=(player_pos.x, player_pos.y))
    screen.blit(player_rotated, rotated_rect)
    screen.blit(enemy_img, (int(enemy_pos.x) - 35, int(enemy_pos.y) - 35))

    pygame.display.flip()

pygame.quit()