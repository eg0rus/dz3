import pygame
import random

pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()


class Player:
    def __init__(self, x, y, img_path, scale=(75, 75)):
        self.img = pygame.image.load(img_path)
        self.img = pygame.transform.scale(self.img, scale)
        self.pos = pygame.Vector2(x, y)
        self.rotated = pygame.transform.rotate(self.img, 152)
        self.rect = self.rotated.get_rect(center=(self.pos.x, self.pos.y))
        self.rotation_offset = 0

    def move(self, dx, dy, dt, rotation):
        self.pos.x += dx * dt
        self.pos.y += dy * dt
        self.rotation_offset = rotation
        self.rotated = pygame.transform.rotate(self.img, 62 + self.rotation_offset)
        self.rect = self.rotated.get_rect(center=(self.pos.x, self.pos.y))

    def clamp(self, min_x, max_x, min_y, max_y):
        self.pos.x = max(min_x, min(max_x, self.pos.x))
        self.pos.y = max(min_y, min(max_y, self.pos.y))
        self.rect.center = (self.pos.x, self.pos.y)


class Coin:
    def __init__(self, x, y, img_path, scale=(30, 30)):
        self.img = pygame.image.load(img_path)
        self.img = pygame.transform.scale(self.img, scale)
        self.pos = pygame.Vector2(x, y)

    def draw(self, screen):
        screen.blit(self.img, (int(self.pos.x) - 15, int(self.pos.y) - 15))

    def get_rect(self):
        return pygame.Rect(self.pos.x - 15, self.pos.y - 15, 30, 30)


class Enemy:
    frame = 0

    def __init__(self, x, y, img_path, scale=(70, 70)):
        a = pygame.image.load("images\\pipo-enemy047a.png")
        b = pygame.image.load("images\\pipo-enemy047a2.png")
        self.anim = [a, b]
        self.animstion_timer = 0
        self.anim_frame_speed = 0.5
        self.img = pygame.image.load(img_path)
        self.img = pygame.transform.scale(self.img, scale)
        self.pos = pygame.Vector2(x, y)
        self.rect = pygame.Rect(self.pos.x - 20, self.pos.y - 20, 40, 40)

    def move_towards(self, target, speed, dt, walls):
        direction = target - self.pos
        if direction.length() > 0:
            direction.normalize_ip()
            new_pos = self.pos + direction * speed * dt
            old_pos = self.pos
            self.pos = new_pos
            self.rect.center = (self.pos.x, self.pos.y)
            for wall in walls:
                if self.rect.colliderect(wall.get_rect()):
                    self.pos = old_pos
                    self.rect.center = (self.pos.x, self.pos.y)
                    break

    def clamp(self, min_x, max_x, min_y, max_y):
        self.pos.x = max(min_x, min(max_x, self.pos.x))
        self.pos.y = max(min_y, min(max_y, self.pos.y))
        self.rect.center = (self.pos.x, self.pos.y)

    def draw(self, screen, dt):
        frame = self.get_animation_frame(dt)
        screen.blit(frame, (int(self.pos.x) - frame.get_width() // 2, int(self.pos.y) - frame.get_height() // 2))

    def get_animation_frame(self, dt):
        self.animstion_timer += dt
        if self.animstion_timer >= self.anim_frame_speed:
            self.frame += 1
            if self.frame == len(self.anim):
                self.frame = 0
            self.animstion_timer = 0
        return self.anim[self.frame]


class Wall:
    def __init__(self, x, y, img_path, scale=(50, 50)):
        self.img = pygame.image.load(img_path)
        self.img = pygame.transform.scale(self.img, scale)
        self.pos = pygame.Vector2(x, y)
        self.rect = pygame.Rect(x - scale[0] // 2, y - scale[1] // 2, scale[0], scale[1])

    def draw(self, screen):
        screen.blit(self.img, (int(self.pos.x) - 25, int(self.pos.y) - 25))

    def get_rect(self):
        return self.rect


class Game:  # <-- ДОБАВЛЕН КЛАСС GAME
    def __init__(self):
        self.screen = screen
        self.clock = clock
        self.running = True
        self.show_hitboxes = False
        self.score = 0

        self.background_img = pygame.image.load("images\\background.jpg")
        self.background_img = pygame.transform.scale(self.background_img, (800, 800))

        self.player = Player(400, 500, "images\\n1234.png", (75, 75))
        self.enemy_obj = Enemy(400, 100, "images\\enemy.png", (70, 70))

        self.coins = []
        for i in range(5):
            self.coins.append(pygame.Vector2(random.randint(20, 780), random.randint(20, 780)))

        self.money_img = pygame.image.load("images\\money.png")
        self.money_img = pygame.transform.scale(self.money_img, (30, 30))

        self.walls = []
        for i in range(3):
            wall_x = random.randint(50, 750)
            wall_y = random.randint(50, 750)
            self.walls.append(Wall(wall_x, wall_y, "images\\wall.png", (50, 50)))

        self.collision_rect = pygame.Rect(0, 0, 40, 40)
        self.enemy_rect = pygame.Rect(self.enemy_obj.pos.x - 20, self.enemy_obj.pos.y - 20, 40, 40)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_h:
                self.show_hitboxes = not self.show_hitboxes

    def handle_input(self, dt):
        keys = pygame.key.get_pressed()
        move_x = 0
        move_y = 0
        rotation = 0

        if keys[pygame.K_a]:
            move_x = -300
            rotation = 180
        if keys[pygame.K_d]:
            move_x = 300
            rotation = 0
        if keys[pygame.K_w]:
            move_y = -300
            rotation = 90
        if keys[pygame.K_s]:
            move_y = 300
            rotation = 270

        if move_x != 0 and move_y != 0:
            move_x = move_x * 0.707
            move_y = move_y * 0.707
            if move_x > 0 and move_y < 0:
                rotation = 45
            elif move_x > 0 and move_y > 0:
                rotation = 315
            elif move_x < 0 and move_y < 0:
                rotation = 135
            elif move_x < 0 and move_y > 0:
                rotation = 225

        self.player.move(move_x, move_y, dt, rotation)

    def update(self, dt):
        self.handle_input(dt)

        self.enemy_obj.move_towards(self.player.pos, 200, dt, self.walls)
        self.enemy_obj.clamp(20, 780, 20, 780)
        self.player.clamp(20, 780, 20, 780)

        self.collision_rect.center = (self.player.pos.x, self.player.pos.y)
        self.enemy_rect.center = (self.enemy_obj.pos.x, self.enemy_obj.pos.y)

        for wall in self.walls:
            if self.collision_rect.colliderect(wall.get_rect()):
                if self.player.pos.x < wall.pos.x:
                    self.player.pos.x = wall.get_rect().left - 20
                elif self.player.pos.x > wall.pos.x:
                    self.player.pos.x = wall.get_rect().right + 20
                if self.player.pos.y < wall.pos.y:
                    self.player.pos.y = wall.get_rect().top - 20
                elif self.player.pos.y > wall.pos.y:
                    self.player.pos.y = wall.get_rect().bottom + 20
                self.collision_rect.center = (self.player.pos.x, self.player.pos.y)
                self.player.rect.center = (self.player.pos.x, self.player.pos.y)

        for coin in self.coins[:]:
            if (self.player.pos - coin).length() < 30:
                self.coins.remove(coin)
                self.score += 1
                new_coin = pygame.Vector2(random.randint(20, 780), random.randint(20, 780))
                self.coins.append(new_coin)
                print(f"Score: {self.score}")

        if self.collision_rect.colliderect(self.enemy_rect):
            self.running = False

    def draw(self, dt):
        self.screen.blit(self.background_img, (0, 0))

        for coin in self.coins:
            self.screen.blit(self.money_img, (int(coin.x) - 15, int(coin.y) - 15))

        self.screen.blit(self.player.rotated, self.player.rect)

        if self.show_hitboxes:
            pygame.draw.rect(self.screen, (0, 255, 0), self.collision_rect, 2)
            pygame.draw.rect(self.screen, (255, 0, 0), self.enemy_rect, 2)
            for coin in self.coins:
                coin_rect = pygame.Rect(coin.x - 15, coin.y - 15, 30, 30)
                pygame.draw.rect(self.screen, (255, 215, 0), coin_rect, 2)
            for wall in self.walls:
                pygame.draw.rect(self.screen, (0, 0, 255), wall.get_rect(), 2)

        self.enemy_obj.draw(self.screen, dt)

        for wall in self.walls:
            wall.draw(self.screen)

        pygame.display.flip()

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000
            self.handle_events()
            self.update(dt)
            self.draw(dt)
        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()