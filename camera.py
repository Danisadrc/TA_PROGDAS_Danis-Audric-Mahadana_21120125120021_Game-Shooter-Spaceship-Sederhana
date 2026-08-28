import pygame

class Camera:
    def __init__(self):
        self.offset_x = 0
        self.offset_y = 0
        
    def update(self, target):
        self.offset_x = target.rect.centerx - 400
        self.offset_y = target.rect.centery - 300
        
    def apply(self, rect):
        return rect.move(-self.offset_x, -self.offset_y)