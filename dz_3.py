import pygame
import random

pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()



class Player:
    def __init__(self, x, y, img_path):
        self.img = pygame.image.load(img_path)
        self.img = pygame.transform.scale(self.img, (75, 75))
        self.pos = pygame.Vector2(x, y)
        self.angle = 0
        self.speed = 300

    def update(self, keys, dt, walls, coins, enemies):
        move_x = 0
        move_y = 0

        if keys[pygame.K_a]:
            move_x = -self.speed
            self.angle = 180
        if keys[pygame.K_d]:
            move_x = self.speed
            self.angle = 0
        if keys[pygame.K_w]:
            move_y = -self.speed
            self.angle = 90
        if keys[pygame.K_s]:
            move_y = self.speed
            self.angle = 270

        if move_x != 0 and move_y != 0:
            move_x *= 0.707
            move_y *= 0.707

        new_pos = self.pos + pygame.Vector2(move_x * dt, move_y * dt)
        temp_rect = pygame.Rect(new_pos.x - 37, new_pos.y - 37, 75, 75)

        collision = False
        for wall in walls:
            if temp_rect.colliderect(wall.rect):
                collision = True
                break

        if not collision:
            self.pos = new_pos

        self.pos.x = max(20, min(780, self.pos.x))
        self.pos.y = max(20, min(780, self.pos.y))

    def draw(self, screen):
        rotated = pygame.transform.rotate(self.img, -self.angle)
        rect = rotated.get_rect(center=(self.pos.x, self.pos.y))
        screen.blit(rotated, rect)

    def get_rect(self):
        return pygame.Rect(self.pos.x - 37, self.pos.y - 37, 75, 75)


class Enemy:
    def __init__(self, x, y, img_path):
        self.img = pygame.image.load(img_path)
        self.img = pygame.transform.scale(self.img, (70, 70))
        self.pos = pygame.Vector2(x, y)
        self.speed = 200

    def update(self, target, dt, walls):
        direction = target - self.pos
        if direction.length() > 0:
            direction.normalize_ip()
            new_pos = self.pos + direction * self.speed * dt
            new_rect = pygame.Rect(new_pos.x - 35, new_pos.y - 35, 70, 70)

            collision = False
            for wall in walls:
                if new_rect.colliderect(wall.rect):
                    collision = True
                    break

            if not collision:
                self.pos = new_pos

    def draw(self, screen):
        screen.blit(self.img, (int(self.pos.x) - 35, int(self.pos.y) - 35))

    def get_rect(self):
        return pygame.Rect(self.pos.x - 35, self.pos.y - 35, 70, 70)


class Coin:
    def __init__(self, x, y, img_path):
        self.img = pygame.image.load(img_path)
        self.img = pygame.transform.scale(self.img, (30, 30))
        self.pos = pygame.Vector2(x, y)

    def draw(self, screen):
        screen.blit(self.img, (int(self.pos.x) - 15, int(self.pos.y) - 15))

    def get_rect(self):
        return pygame.Rect(self.pos.x - 15, self.pos.y - 15, 30, 30)


class Wall:
    def __init__(self, x, y, img_path):
        self.img = pygame.image.load(img_path)
        self.img = pygame.transform.scale(self.img, (50, 50))
        self.pos = pygame.Vector2(x, y)
        self.rect = pygame.Rect(x - 25, y - 25, 50, 50)

    def draw(self, screen):
        screen.blit(self.img, (self.pos.x - 25, self.pos.y - 25))


class Background:
    def __init__(self, img_path):
        self.img = pygame.image.load(img_path)
        self.img = pygame.transform.scale(self.img, (800, 800))

    def draw(self, screen):
        screen.blit(self.img, (0, 0))


class Game:
    def __init__(self):
        self.background = Background("images\\background.jpg")
        self.player = Player(400, 500, "images\\n1234.png")
        self.enemy = Enemy(400, 100, "images\\enemy.png")
        self.coins = []
        self.walls = []
        self.score = 0
        self.running = True

        for i in range(5):
            self.coins.append(Coin(random.randint(20, 780), random.randint(20, 780), "images\\money.png"))

        for i in range(5):
            self.walls.append(Wall(random.randint(50, 750), random.randint(50, 750), "images\\wall.png"))

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.player.update(keys, dt, self.walls, self.coins, self.enemy)
        self.enemy.update(self.player.pos, dt, self.walls)

        for coin in self.coins[:]:
            if self.player.get_rect().colliderect(coin.get_rect()):
                self.coins.remove(coin)
                self.score += 1
                self.coins.append(Coin(random.randint(20, 780), random.randint(20, 780), "images\\money.png"))

        if self.player.get_rect().colliderect(self.enemy.get_rect()):
            self.running = False

    def draw(self):
        self.background.draw(screen)

        for wall in self.walls:
            wall.draw(screen)

        for coin in self.coins:
            coin.draw(screen)

        self.player.draw(screen)
        self.enemy.draw(screen)

        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {self.score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))

        pygame.display.flip()

    def run(self):
        while self.running:
            dt = clock.tick(60) / 1000
            self.handle_events()
            self.update(dt)
            self.draw()
        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()