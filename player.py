import pygame
from settings import Settings
from bullet import Bullet
from skill_bullet import LaserBeam, FireballBullet

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        try:
            original_image = pygame.image.load("assets/player/spaceship.png").convert_alpha()
            self.image = pygame.transform.scale(original_image, (50, 30))
        except:
            self.image = pygame.Surface((50, 30))
            self.image.fill((0, 255, 255))
        
        self.rect = self.image.get_rect(center=(Settings.SCREEN_WIDTH//2, Settings.SCREEN_HEIGHT-40))
        self.speed = Settings.PLAYER_SPEED

        self.has_laser = False
        self.laser_ammo = 0
        self.max_laser_ammo = 5
        self.last_laser_shot = 0
        self.laser_cooldown = 500
        self.prev_q = False
        
        self.has_fireball = False
        self.fireball_ammo = 0
        self.max_fireball_ammo = 10
        self.last_fireball_shot = 0
        self.fireball_cooldown = 200

        self.last_normal_shot = 0
        self.normal_cooldown = 300

        self.bullets = pygame.sprite.Group()

    def update(self, keys, current_time):
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.rect.y += self.speed

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(Settings.SCREEN_WIDTH, self.rect.right)
        self.rect.top = max(0, self.rect.top)
        self.rect.bottom = min(Settings.SCREEN_HEIGHT, self.rect.bottom)

        if keys[pygame.K_SPACE] and current_time - self.last_normal_shot > self.normal_cooldown:
            self.shoot_normal()
            self.last_normal_shot = current_time

        current_q = keys[pygame.K_q]
        
        if current_q and not self.prev_q and self.has_laser and self.laser_ammo > 0:
            if current_time - self.last_laser_shot > self.laser_cooldown:
                self.shoot_laser()
                self.laser_ammo -= 1
                self.last_laser_shot = current_time
                
                if self.laser_ammo <= 0:
                    self.has_laser = False
        
        self.prev_q = current_q

        if keys[pygame.K_e] and self.has_fireball and self.fireball_ammo > 0:
            if current_time - self.last_fireball_shot > self.fireball_cooldown:
                self.shoot_fireball()
                self.fireball_ammo -= 1
                self.last_fireball_shot = current_time
                if self.fireball_ammo <= 0:
                    self.has_fireball = False

        for bullet in self.bullets:
            bullet.update(current_time)
        
        for bullet in self.bullets.copy():
            if not bullet.alive:
                self.bullets.remove(bullet)

    def shoot_laser(self):
        laser = LaserBeam(self.rect.centerx, self.rect.top)
        self.bullets.add(laser)

    def shoot_normal(self):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        self.bullets.add(bullet)

    def shoot_fireball(self):
        fireball = FireballBullet(self.rect.centerx, self.rect.top)
        self.bullets.add(fireball)

    def acquire_skill(self, skill_type):
        if skill_type == "laser":
            self.has_laser = True
            self.laser_ammo = min(self.max_laser_ammo, self.laser_ammo + 5)
            
        elif skill_type == "fireball":
            self.has_fireball = True
            new_ammo = self.fireball_ammo + 6
            self.fireball_ammo = min(self.max_fireball_ammo, new_ammo)

    def draw_bullets(self, screen):
        for bullet in self.bullets:
            if hasattr(bullet, "draw"):
                bullet.draw(screen)
            elif hasattr(bullet, "image") and hasattr(bullet, "rect"):
                screen.blit(bullet.image, bullet.rect)
    
    def draw_skill_ui(self, screen, font):
        y_pos = 10
        
        if self.has_laser:
            laser_text = font.render(f"Q: LASER ({self.laser_ammo}/{self.max_laser_ammo})", True, (0, 255, 255))
            
            bar_width = 100
            bar_height = 8
            bar_x = Settings.SCREEN_WIDTH - 150
            bar_y = y_pos + 25
            
            pygame.draw.rect(screen, (50, 50, 50), 
                           (bar_x, bar_y, bar_width, bar_height))
            
            fill_width = int(bar_width * (self.laser_ammo / self.max_laser_ammo))
            pygame.draw.rect(screen, (0, 255, 255),
                           (bar_x, bar_y, fill_width, bar_height))
        else:
            laser_text = font.render("Q: LASER -", True, (100, 100, 100))
        
        screen.blit(laser_text, (Settings.SCREEN_WIDTH - 150, y_pos))
        
        if self.has_fireball:
            fire_text = font.render(f"E: FIREBALL [{self.fireball_ammo}/{self.max_fireball_ammo}]", True, (255, 165, 0))
            
            bar_width = 100
            bar_height = 8
            bar_x = Settings.SCREEN_WIDTH - 150
            bar_y = y_pos + 65
            
            pygame.draw.rect(screen, (50, 50, 50), 
                           (bar_x, bar_y, bar_width, bar_height))
            
            fill_width = int(bar_width * (self.fireball_ammo / self.max_fireball_ammo))
            pygame.draw.rect(screen, (255, 165, 0),
                           (bar_x, bar_y, fill_width, bar_height))
        else:
            fire_text = font.render(f"E: FIREBALL [0/{self.max_fireball_ammo}]", True, (100, 100, 100))
        screen.blit(fire_text, (Settings.SCREEN_WIDTH - 150, y_pos + 40))

    def set_laser_sounds(self, start_sound, loop_sound, end_sound):
        pass
    
    def get_laser_hitbox(self):
        return None