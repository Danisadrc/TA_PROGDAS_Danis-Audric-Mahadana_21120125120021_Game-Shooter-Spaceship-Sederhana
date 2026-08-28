import pygame
import random
from settings import Settings

class Item(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.item_type = random.choice(["laser", "fireball"])
        
        if self.item_type == "laser":
            try:
                original_image = pygame.image.load("assets/items/lasser.png").convert_alpha()
                self.image = pygame.transform.scale(original_image, (25, 25))
            except:
                self.image = pygame.Surface((25, 25))
                self.image.fill((0, 255, 255))  # Cyan
        else:  # fireball
            try:
                original_image = pygame.image.load("assets/items/fireball.png").convert_alpha()
                self.image = pygame.transform.scale(original_image, (25, 25))
            except:
                self.image = pygame.Surface((25, 25))
                self.image.fill((255, 165, 0))  # Orange
                
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        self.speed = 2
        
    def update(self):
        self.rect.y += self.speed
        if self.rect.top > Settings.SCREEN_HEIGHT:
            self.kill()
            
    def draw(self, screen):
        screen.blit(self.image, self.rect)