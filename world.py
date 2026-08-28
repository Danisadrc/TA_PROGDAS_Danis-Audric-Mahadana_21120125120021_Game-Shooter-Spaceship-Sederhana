import pygame
from settings import Settings

class World:
    def __init__(self):
        self.tiles = pygame.sprite.Group()
        self.create_test_world()
        
    def create_test_world(self):
        for x in range(0, 2000, Settings.TILE_SIZE):
            for y in range(400, 600, Settings.TILE_SIZE):
                tile = pygame.sprite.Sprite()
                tile.image = pygame.Surface((Settings.TILE_SIZE, Settings.TILE_SIZE))
                tile.image.fill((100, 100, 100))
                tile.rect = tile.image.get_rect()
                tile.rect.x = x
                tile.rect.y = y
                self.tiles.add(tile)
    
    def draw(self, screen, camera):
        for tile in self.tiles:
            screen.blit(tile.image, camera.apply(tile.rect))