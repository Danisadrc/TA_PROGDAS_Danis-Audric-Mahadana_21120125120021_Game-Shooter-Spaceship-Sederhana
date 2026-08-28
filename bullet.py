import pygame
from settings import Settings

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((4, 10))
        self.image.fill((255, 255, 0))
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 10
        self.alive = True
        self.damage = 1
    
    def update(self, current_time=None):  
        self.rect.y -= self.speed
        if self.rect.bottom < 0:
            self.alive = False
            self.kill()
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)