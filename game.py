import pygame
import random
from settings import Settings
from player import Player
from enemy import Enemy
from boss import Boss
from item import Item
from skill_bullet import LaserBeam, FireballBullet
from level import LevelManager

class Game:
    def __init__(self, screen=None):
        if not pygame.get_init():
            pygame.init()
            
        if screen:
            self.screen = screen
        else:
            self.screen = pygame.display.set_mode((Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT))
            
        pygame.display.set_caption("Space Shooter 2D")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_won = False
        self.game_over = False
        
        self.player = Player()
        self.enemies = pygame.sprite.Group()
        self.boss = None
        self.items = pygame.sprite.Group()
        self.all_sprites = pygame.sprite.Group()
        
        self.all_sprites.add(self.player)
        self.spawn_timer = 0
        self.item_spawn_timer = 0
        
        self.score = 0
        self.level_manager = LevelManager()
        self.current_level = self.level_manager.level
        self.current_wave = self.level_manager.wave
        self.max_waves = self.level_manager.max_waves
        self.enemies_killed = 0
        self.enemies_per_wave = self.level_manager.kills_required
        self.boss_active = False
        self.player_health = 3
        self.level_transition = False
        self.level_transition_until = 0
        self.completed_level = 0
        
        try:
            self.title_font = pygame.font.Font("assets/fonts/advanced_pixel-7.ttf", 32)
            self.ui_font = pygame.font.Font("assets/fonts/advanced_pixel-7.ttf", 24)
            self.small_font = pygame.font.Font("assets/fonts/advanced_pixel-7.ttf", 18)
            self.victory_font = pygame.font.Font("assets/fonts/advanced_pixel-7.ttf", 48)
        except:
            self.title_font = pygame.font.SysFont('arial', 32, bold=True)
            self.ui_font = pygame.font.SysFont('arial', 24, bold=True)
            self.small_font = pygame.font.SysFont('arial', 18)
            self.victory_font = pygame.font.SysFont('arial', 48, bold=True)
        
        self.heart_icon = self.load_heart_icon()
        self.stage_icon = self.load_stage_icon()
    
    def load_heart_icon(self):
        try:
            heart = pygame.image.load("assets/ui/Heart.png").convert_alpha()
            return pygame.transform.scale(heart, (30, 30))
        except:
            surf = pygame.Surface((30, 30), pygame.SRCALPHA)
            pygame.draw.polygon(surf, (255, 0, 0), [
                (15, 5), (20, 10), (25, 5), (23, 15), 
                (25, 25), (15, 30), (5, 25), (7, 15), (5, 5)
            ])
            return surf
    
    def load_stage_icon(self):
        try:
            stage = pygame.image.load("assets/ui/stage.png").convert_alpha()
            return pygame.transform.scale(stage, (25, 25))
        except:
            surf = pygame.Surface((25, 25), pygame.SRCALPHA)
            pygame.draw.rect(surf, (0, 255, 255), (0, 0, 25, 25), border_radius=5)
            pygame.draw.rect(surf, (255, 255, 255), (5, 5, 15, 15))
            return surf

    def draw_modern_gui(self):
        panel_width = 180
        panel_height = 120
        panel_bg = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        panel_bg.fill((0, 0, 0, 150))
        self.screen.blit(panel_bg, (10, 10))
        
        pygame.draw.rect(self.screen, (255, 255, 255), (10, 10, panel_width, panel_height), 2, border_radius=8)
        
        score_label = self.small_font.render("SCORE", True, (200, 200, 200))
        score_text = self.ui_font.render(f"{self.score:06d}", True, (255, 255, 0))
        self.screen.blit(score_label, (20, 20))
        self.screen.blit(score_text, (20, 40))
        
        stage_label = self.small_font.render("STAGE", True, (200, 200, 200))
        stage_text = self.ui_font.render(f"LV {self.current_level:02d}", True, (0, 255, 255))
        self.screen.blit(stage_label, (20, 70))
        self.screen.blit(stage_text, (20, 90))
        
        lives_label = self.small_font.render("LIVES", True, (200, 200, 200))
        self.screen.blit(lives_label, (100, 70))
        
        for i in range(self.player_health):
            self.screen.blit(self.heart_icon, (100 + i * 25, 90))
        
        if self.boss and self.boss.health > 0:
            boss_panel = pygame.Surface((300, 40), pygame.SRCALPHA)
            boss_panel.fill((0, 0, 0, 180))
            self.screen.blit(boss_panel, (Settings.SCREEN_WIDTH // 2 - 150, Settings.SCREEN_HEIGHT - 50))
            
            pygame.draw.rect(self.screen, (255, 0, 0), 
                            (Settings.SCREEN_WIDTH // 2 - 150, Settings.SCREEN_HEIGHT - 50, 300, 40), 
                            2, border_radius=5)
            
            health_percent = self.boss.health / self.boss.max_health
            health_width = int(290 * health_percent)
            health_color = (
                int(255 * (1 - health_percent)),
                int(255 * health_percent),
                0
            )
            
            health_fill = pygame.Surface((health_width, 30), pygame.SRCALPHA)
            health_fill.fill((*health_color, 200))
            self.screen.blit(health_fill, (Settings.SCREEN_WIDTH // 2 - 145, Settings.SCREEN_HEIGHT - 45))

    def draw_level_transition(self):
        overlay = pygame.Surface((Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 20, 205))
        self.screen.blit(overlay, (0, 0))
        title = self.victory_font.render(f"LEVEL {self.completed_level} COMPLETE", True, (0, 255, 255))
        subtitle = self.ui_font.render("SECTOR CLEARED", True, (255, 255, 255))
        next_text = self.small_font.render(f"Next sector: Level {self.current_level}", True, (220, 220, 220))
        self.screen.blit(title, (Settings.SCREEN_WIDTH//2 - title.get_width()//2, 185))
        self.screen.blit(subtitle, (Settings.SCREEN_WIDTH//2 - subtitle.get_width()//2, 245))
        self.screen.blit(next_text, (Settings.SCREEN_WIDTH//2 - next_text.get_width()//2, 285))

    def draw_victory_screen(self):
        overlay = pygame.Surface((Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        victory_text = self.victory_font.render("VICTORY!", True, (255, 215, 0))
        score_text = self.ui_font.render(f"FINAL SCORE: {self.score:06d}", True, (255, 255, 255))
        wave_text = self.ui_font.render(f"COMPLETED ALL {self.max_waves} WAVES!", True, (255, 255, 255))
        
        self.screen.blit(victory_text, (Settings.SCREEN_WIDTH//2 - victory_text.get_width()//2, 150))
        self.screen.blit(score_text, (Settings.SCREEN_WIDTH//2 - score_text.get_width()//2, 220))
        self.screen.blit(wave_text, (Settings.SCREEN_WIDTH//2 - wave_text.get_width()//2, 250))
        
        continue_text = self.small_font.render("Press SPACE to play again or ESC to quit", True, (200, 200, 200))
        self.screen.blit(continue_text, (Settings.SCREEN_WIDTH//2 - continue_text.get_width()//2, 350))

    def spawn_enemy(self):
        enemy_type = 1 if random.random() >= self.level_manager.enemy_type2_chance else 2
        enemy = Enemy(enemy_type, self.current_level, self.current_wave)
        self.enemies.add(enemy)
        self.all_sprites.add(enemy)
        
    def spawn_item(self, x, y):
        item = Item(x, y)
        self.items.add(item)
        self.all_sprites.add(item)
        
    def spawn_boss(self):
        for enemy in self.enemies:
            enemy.kill()
        
        self.boss = Boss(self.current_level)
        self.all_sprites.add(self.boss)
        self.boss_active = True

    def handle_events(self, event=None):
        if event:
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if self.game_won or self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.__init__(self.screen)
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.KEYDOWN and (self.game_won or self.game_over):
                    if event.key == pygame.K_SPACE:
                        self.__init__(self.screen)
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
                
    def update(self):
        if self.game_won:
            return

        current_time = pygame.time.get_ticks()
        if self.level_transition:
            if current_time >= self.level_transition_until:
                self.level_transition = False
                self.spawn_timer = 0
            else:
                return
        
        keys = pygame.key.get_pressed()
        
        self.player.update(keys, current_time)
        
        if not self.boss_active:
            self.spawn_timer += 1
            if self.spawn_timer >= self.level_manager.spawn_rate:
                self.spawn_enemy()
                self.spawn_timer = 0
                
            self.item_spawn_timer += 1
            if self.item_spawn_timer >= 400:
                if random.random() < self.level_manager.item_chance:
                    x = random.randint(50, Settings.SCREEN_WIDTH - 50)
                    self.spawn_item(x, -20)
                self.item_spawn_timer = 0
                
            self.enemies.update()
            self.items.update()
            
            self.handle_collisions(current_time)
                    
        else:
            self.handle_boss_section(current_time)
        
        if pygame.sprite.spritecollide(self.player, self.enemies, True):
            self.player_health -= 1
            if self.player_health <= 0:
                self.game_over = True
                self.running = False
                
        items_collected = pygame.sprite.spritecollide(self.player, self.items, True)
        for item in items_collected:
            self.player.acquire_skill(item.item_type)

    def handle_collisions(self, current_time):
        for bullet in self.player.bullets:
            if isinstance(bullet, LaserBeam):
                if bullet.active and bullet.can_deal_damage(current_time):
                    laser_hitbox = bullet.get_hitbox()
                    if laser_hitbox:
                        for enemy in self.enemies:
                            if laser_hitbox.colliderect(enemy.rect):
                                if enemy.hit(bullet.damage):
                                    self.score += enemy.score_value
                                    self.enemies_killed += 1
                                    self.level_manager.add_kill()
                                    enemy.kill()
                                    
                                    if random.random() < 0.15:
                                        self.spawn_item(enemy.rect.centerx, enemy.rect.centery)
                                    
                                    if self.level_manager.wave_complete():
                                        if self.current_wave >= self.level_manager.max_waves:
                                            self.spawn_boss()
                                        else:
                                            self.current_wave = self.level_manager.next_wave()
                                            self.enemies_killed = 0
                                            self.enemies_per_wave = self.level_manager.kills_required
                                
                                bullet.mark_damage_dealt(current_time)
                                break
            else:
                enemies_hit = pygame.sprite.spritecollide(bullet, self.enemies, False)
                for enemy in enemies_hit:
                    damage = bullet.damage if hasattr(bullet, 'damage') else 1
                    
                    if enemy.hit(damage):
                        self.score += enemy.score_value
                        self.enemies_killed += 1
                        self.level_manager.add_kill()
                        enemy.kill()
                        
                        if random.random() < 0.15:
                            self.spawn_item(enemy.rect.centerx, enemy.rect.centery)
                    
                    bullet.kill()
                    
                    if self.level_manager.wave_complete():
                        if self.current_wave >= self.level_manager.max_waves:
                            self.spawn_boss()
                        else:
                            self.current_wave = self.level_manager.next_wave()
                            self.enemies_killed = 0
                            self.enemies_per_wave = self.level_manager.kills_required

    def handle_boss_section(self, current_time):
        if not self.boss:
            return
            
        self.boss.update()
        
        player_bullets_copy = list(self.player.bullets)
        
        for bullet in player_bullets_copy:
            if not bullet.alive:
                continue
                
            if not self.boss:
                break
                
            if self.boss.rect.colliderect(bullet.rect):
                damage = bullet.damage if hasattr(bullet, 'damage') else 1
                
                if self.boss.hit(damage):
                    self.score += 200 + (self.current_wave * 50)
                    self.boss.kill()
                    self.boss = None
                    self.boss_active = False
                    self.enemies_killed = 0
                    self.current_wave = 1
                    self.completed_level = self.current_level
                    self.level_manager.next_level()
                    self.current_level = self.level_manager.level
                    self.current_wave = self.level_manager.wave
                    self.max_waves = self.level_manager.max_waves
                    self.enemies_per_wave = self.level_manager.kills_required
                    self.level_transition = True
                    self.level_transition_until = current_time + 1400
                    self.spawn_timer = 0
                
                if not isinstance(bullet, LaserBeam):
                    bullet.kill()
        
        if self.boss and hasattr(self.boss, 'bullets'):
            boss_bullets_copy = list(self.boss.bullets)
            
            for bullet in boss_bullets_copy:
                if bullet.rect.colliderect(self.player.rect):
                    bullet.kill()
                    self.player_health -= 1
                    if self.player_health <= 0:
                        self.running = False

    def render(self):
        if self.game_over:
            self.draw_game_over_screen()
            pygame.display.flip()
            return
                
        if self.game_won:
            self.draw_victory_screen()
            pygame.display.flip()
            return
            
        for y in range(Settings.SCREEN_HEIGHT):
            color_value = max(0, 50 - y // 15)
            pygame.draw.line(self.screen, (0, 0, color_value), (0, y), (Settings.SCREEN_WIDTH, y))
            
        for sprite in self.all_sprites:
            self.screen.blit(sprite.image, sprite.rect)
                
        self.player.draw_bullets(self.screen)
        if self.boss:
            self.boss.draw_bullets(self.screen)
            
        self.player.draw_skill_ui(self.screen, self.small_font)
            
        self.draw_modern_gui()
        if self.level_transition:
            self.draw_level_transition()
    
        pygame.display.flip()
        
    def draw_game_over_screen(self):
        overlay = pygame.Surface((Settings.SCREEN_WIDTH, Settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.victory_font.render("GAME OVER", True, (255, 50, 50))
        score_text = self.ui_font.render(f"SCORE: {self.score:06d}", True, (255, 255, 255))
        wave_text = self.ui_font.render(f"LEVEL REACHED: {self.current_level}", True, (255, 255, 255))
        
        self.screen.blit(game_over_text, (Settings.SCREEN_WIDTH//2 - game_over_text.get_width()//2, 150))
        self.screen.blit(score_text, (Settings.SCREEN_WIDTH//2 - score_text.get_width()//2, 220))
        self.screen.blit(wave_text, (Settings.SCREEN_WIDTH//2 - wave_text.get_width()//2, 250))
        
        continue_text = self.small_font.render("Press SPACE to play again or ESC to quit", True, (200, 200, 200))
        self.screen.blit(continue_text, (Settings.SCREEN_WIDTH//2 - continue_text.get_width()//2, 350))

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(Settings.FPS)
            
        pygame.quit()