import pygame
from settings import Settings

class BossBullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        try:
          
            original_image = pygame.image.load("assets/player/bullet.png").convert_alpha()
            self.image = pygame.transform.scale(original_image, (15, 25))
        except:
            print("Gambar boss_bullet.png tidak ditemukan! Pakai placeholder...")
            self.image = pygame.Surface((8, 20))
            self.image.fill((255, 0, 0))  
        
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.top = y
        self.speed = 5
        
    def update(self):
        self.rect.y += self.speed  
        
     
        if self.rect.top > Settings.SCREEN_HEIGHT:
            self.kill()
            
    def draw(self, screen):
        screen.blit(self.image, self.rect)