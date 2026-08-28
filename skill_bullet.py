import pygame
import math
import random
from settings import Settings

class LaserBeam(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        self.length = 600
        self.thickness = 4
        self.color = (0, 255, 255)
        self.glow_color = (100, 255, 255)
        
        self.image = pygame.Surface((self.thickness, self.length), pygame.SRCALPHA)
        
        pygame.draw.line(self.image, self.glow_color, 
                        (self.thickness//2, 0), 
                        (self.thickness//2, self.length), 
                        2)
        
        pygame.draw.line(self.image, self.color,
                        (self.thickness//2, 0),
                        (self.thickness//2, self.length),
                        self.thickness)
        
        for i in range(0, self.length, 20):
            if random.random() < 0.3:
                particle_size = random.randint(2, 4)
                particle_color = (
                    random.randint(200, 255),
                    random.randint(200, 255),
                    random.randint(200, 255)
                )
                particle_x = self.thickness//2
                pygame.draw.circle(self.image, particle_color,
                                 (particle_x, i),
                                 particle_size)
        
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = 30
        self.damage = 0.3
        self.piercing = True
        self.hit_enemies = []
        
        self.alive = True
        self.active = True
        
        self.particles = []
        self.spawn_time = pygame.time.get_ticks()
        
    def update(self, current_time=None):
        self.rect.y -= self.speed
        
        if self.rect.bottom < 0:
            self.alive = False
            self.kill()
            
        if current_time:
            if current_time - self.spawn_time > 50:
                self.add_particle_effect()
                self.spawn_time = current_time
        else:
            current_time = pygame.time.get_ticks()
            if current_time - self.spawn_time > 50:
                self.add_particle_effect()
                self.spawn_time = current_time
            
        for particle in self.particles[:]:
            particle[1] += particle[3]
            particle[4] -= 2
            if particle[4] <= 0:
                self.particles.remove(particle)
                
    def add_particle_effect(self):
        for _ in range(3):
            particle_size = random.randint(1, 3)
            particle_x = self.rect.centerx + random.randint(-10, 10)
            particle_y = self.rect.bottom - random.randint(0, 20)
            particle_speed = random.uniform(0.5, 2.0)
            particle_color = (
                random.randint(100, 255),
                random.randint(200, 255),
                random.randint(200, 255),
                random.randint(150, 255)
            )
            
            self.particles.append([
                particle_size,
                particle_y,
                particle_x,
                particle_speed,
                255,
                particle_color
            ])
            
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
        for particle in self.particles:
            size, y, x, speed, alpha, color = particle
            if len(color) == 4:
                surface = pygame.Surface((size*2, size*2), pygame.SRCALPHA)
                pygame.draw.circle(surface, color, (size, size), size)
                surface.set_alpha(alpha)
                screen.blit(surface, (x - size, y - size))
            else:
                surface = pygame.Surface((size*2, size*2))
                surface.set_colorkey((0, 0, 0))
                pygame.draw.circle(surface, color, (size, size), size)
                surface.set_alpha(alpha)
                screen.blit(surface, (x - size, y - size))
                
        glow_surface = pygame.Surface((self.rect.width + 20, self.rect.height), pygame.SRCALPHA)
        for i in range(5):
            alpha = 50 - i * 10
            thickness = self.thickness + i * 4
            color = (100, 255, 255, alpha)
            pygame.draw.line(glow_surface, color,
                           (glow_surface.get_width()//2, 0),
                           (glow_surface.get_width()//2, self.length),
                           thickness)
        screen.blit(glow_surface, (self.rect.x - 10, self.rect.y))
    
    def get_hitbox(self):
        return self.rect
    
    def can_deal_damage(self, current_time):
        return True
    
    def mark_damage_dealt(self, current_time):
        pass
    
    def set_position(self, x, y):
        self.rect.centerx = x
        self.rect.bottom = y
    
    def activate(self):
        return True
    
    def add_ammo(self, amount=5):
        pass
    
    def kill(self):
        self.alive = False
        super().kill()


class FireballBullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y
        self.alive = True
        
        self.radius = 8
        self.color = (255, 100, 0)
        self.inner_color = (255, 200, 50)
        
        self.speed = 8
        self.direction = -1
        
        self.pulse_phase = 0
        
        self.rect = pygame.Rect(x - self.radius, y - self.radius, 
                               self.radius * 2, self.radius * 2)
        
        self.damage = 2
    
    def update(self, current_time=None):
        if not self.alive:
            return
        
        self.pulse_phase += 0.1
        
        self.y += self.speed * self.direction
        
        self.rect.center = (int(self.x), int(self.y))
        
        if self.y < -50 or self.y > Settings.SCREEN_HEIGHT + 50:
            self.kill()
    
    def draw(self, screen):
        if not self.alive:
            return
        
        pulse = 0.9 + 0.1 * math.sin(self.pulse_phase * 3)
        current_radius = int(self.radius * pulse)
        
        pygame.draw.circle(screen, self.color, 
                          (int(self.x), int(self.y)), 
                          current_radius)
        
        inner_radius = max(2, current_radius // 2)
        pygame.draw.circle(screen, self.inner_color,
                          (int(self.x), int(self.y)),
                          inner_radius)
        
        highlight_pos = (
            int(self.x - current_radius * 0.3),
            int(self.y - current_radius * 0.3)
        )
        pygame.draw.circle(screen, (255, 255, 200),
                          highlight_pos,
                          max(1, current_radius // 4))
    
    def get_hitbox(self):
        return self.rect
    
    def kill(self):
        self.alive = False
        super().kill()