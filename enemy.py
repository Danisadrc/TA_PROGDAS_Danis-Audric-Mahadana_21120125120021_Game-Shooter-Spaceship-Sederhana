import pygame
import random
from settings import Settings


class Enemy(pygame.sprite.Sprite):
    def __init__(self, enemy_type=1, level=1, wave=1):
        super().__init__()
        self.enemy_type = enemy_type
        self.level = max(1, level)
        self.wave = max(1, wave)

        if enemy_type == 1:
            try:
                original_image = pygame.image.load("assets/enemy/enemy1.png").convert_alpha()
                self.image = pygame.transform.scale(original_image, (40, 40))
            except (pygame.error, FileNotFoundError):
                self.image = pygame.Surface((40, 40))
                self.image.fill((255, 100, 100))
            self.health = 1
            self.speed = random.uniform(1.8, 3.0)
            self.score_value = 10
        else:
            try:
                original_image = pygame.image.load("assets/enemy/enemy2.gif").convert_alpha()
                self.image = pygame.transform.scale(original_image, (50, 50))
            except (pygame.error, FileNotFoundError):
                self.image = pygame.Surface((50, 50))
                self.image.fill((255, 50, 50))
            self.health = 2
            self.speed = random.uniform(1.2, 2.2)
            self.score_value = 25

        difficulty = min(2.2, self.level * 0.035 + self.wave * 0.04)
        self.speed += difficulty
        self.health += min(4, (self.level - 1) // 8)
        self.score_value += (self.level - 1) * 2

        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, Settings.SCREEN_WIDTH - self.rect.width)
        self.rect.y = random.randint(-100, -40)

    def update(self):
        self.rect.y += int(self.speed)
        if self.rect.top > Settings.SCREEN_HEIGHT:
            self.kill()

    def hit(self, damage=1):
        self.health -= damage
        return self.health <= 0
