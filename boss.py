import pygame
from settings import Settings


class Boss(pygame.sprite.Sprite):
    def __init__(self, level):
        super().__init__()
        self.level = max(1, int(level))

        boss_files = {
            1: "assets/boss/boss.png",
            2: "assets/boss/boss2.png",
            3: "assets/boss/boss3.png",
            4: "assets/boss/boss4.png",
            5: "assets/boss/boss5.gif",
        }
        visual_stage = ((self.level - 1) % 5) + 1

        try:
            original_image = pygame.image.load(boss_files[visual_stage]).convert_alpha()
            self.image = pygame.transform.scale(original_image, (150, 100))
        except (pygame.error, FileNotFoundError):
            self.image = pygame.Surface((150, 100))
            colors = [(255, 0, 0), (255, 100, 0), (255, 0, 100), (100, 0, 255), (255, 255, 0)]
            self.image.fill(colors[visual_stage - 1])

        self.rect = self.image.get_rect()
        self.rect.centerx = Settings.SCREEN_WIDTH // 2
        self.rect.top = 50

        # Infinite level scaling with sensible caps.
        self.speed = min(6.0, 2.0 + self.level * 0.12)
        self.health = min(70, 12 + self.level * 3)
        self.max_health = self.health
        self.direction = 1
        self.last_shot = 0
        self.shoot_cooldown = max(420, 1000 - min(500, self.level * 18))

        self.bullets = pygame.sprite.Group()

    def update(self):
        self.rect.x += self.speed * self.direction
        if self.rect.right > Settings.SCREEN_WIDTH - 10:
            self.direction = -1
        if self.rect.left < 10:
            self.direction = 1

        current_time = pygame.time.get_ticks()
        if current_time - self.last_shot > self.shoot_cooldown:
            self.shoot()
            self.last_shot = current_time

        self.bullets.update()

    def shoot(self):
        from boss_bullet import BossBullet
        bullet = BossBullet(self.rect.centerx, self.rect.bottom)
        self.bullets.add(bullet)

    def draw_bullets(self, screen):
        for bullet in self.bullets:
            bullet.draw(screen)

    def hit(self, damage=1):
        self.health -= damage
        return self.health <= 0
