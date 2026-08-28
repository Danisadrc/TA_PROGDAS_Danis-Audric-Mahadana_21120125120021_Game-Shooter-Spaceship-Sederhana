import pygame
from settings import Settings

class MainMenu:
    def __init__(self, screen):
        self.screen = screen
        self.settings = Settings()
        
        try:
            self.background = pygame.image.load("assets/menu/background.png").convert()
            self.background = pygame.transform.scale(self.background, (self.settings.SCREEN_WIDTH, self.settings.SCREEN_HEIGHT))
        except:
            self.background = None
        
        try:
            self.start_btn = pygame.image.load("assets/menu/start.png").convert_alpha()
            self.start_btn = pygame.transform.scale(self.start_btn, (200, 80))
        except:
            self.start_btn = None
            
        try:
            self.howto_btn = pygame.image.load("assets/menu/huh.png").convert_alpha()
            self.howto_btn = pygame.transform.scale(self.howto_btn, (200, 80))
        except:
            self.howto_btn = None
            
        try:
            self.exit_btn = pygame.image.load("assets/menu/exit.png").convert_alpha()
            self.exit_btn = pygame.transform.scale(self.exit_btn, (200, 80))
        except:
            self.exit_btn = None
            
        try:
            self.back_btn = pygame.image.load("assets/menu/back.png").convert_alpha()
            self.back_btn = pygame.transform.scale(self.back_btn, (120, 50))
        except:
            self.back_btn = None
        
        self.start_rect = pygame.Rect(300, 500, 200, 80)    
        self.howto_rect = pygame.Rect(50, 450, 120, 50)    
        self.exit_rect = pygame.Rect(550, 450, 200, 80)     
        self.back_rect = pygame.Rect(50, 500, 120, 50)      
        
        self.current_screen = "main"
        
    def draw_main_menu(self):
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill((0, 0, 30))
        
        if self.start_btn:
            self.screen.blit(self.start_btn, self.start_rect)
        else:
            pygame.draw.rect(self.screen, (0, 255, 0), self.start_rect)
            
        if self.howto_btn:
            self.screen.blit(self.howto_btn, self.howto_rect)
        else:
            pygame.draw.rect(self.screen, (0, 200, 255), self.howto_rect)
            
        if self.exit_btn:
            self.screen.blit(self.exit_btn, self.exit_rect)
        else:
            pygame.draw.rect(self.screen, (255, 0, 0), self.exit_rect)
    
    def draw_how_to_play(self):
        # BACKGROUND MODERN OTOMATIS (tanpa load gambar)
        for y in range(self.settings.SCREEN_HEIGHT):
            color_value = max(0, 50 - y // 15)
            pygame.draw.line(self.screen, (0, 0, color_value), (0, y), (self.settings.SCREEN_WIDTH, y))
        
        # Tambah efek grid modern
        for x in range(0, self.settings.SCREEN_WIDTH, 50):
            pygame.draw.line(self.screen, (100, 100, 150, 30), (x, 0), (x, self.settings.SCREEN_HEIGHT))
        
        for y in range(0, self.settings.SCREEN_HEIGHT, 50):
            pygame.draw.line(self.screen, (100, 100, 150, 30), (0, y), (self.settings.SCREEN_WIDTH, y))
        
        # Overlay gelap
        overlay = pygame.Surface((self.settings.SCREEN_WIDTH, self.settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 20, 200))
        self.screen.blit(overlay, (0, 0))
        
        title_font = pygame.font.SysFont('arial', 36, bold=True)
        title_text = title_font.render("HOW TO PLAY", True, (255, 255, 0))
        self.screen.blit(title_text, (self.settings.SCREEN_WIDTH//2 - title_text.get_width()//2, 50))
        
        controls_font = pygame.font.SysFont('arial', 20)
        controls = [
            "CONTROLS:",
            "• WASD or Arrow Keys - Move Player",
            "• SPACE - Shoot Normal Bullet", 
            "• Q - Use Laser Skill",
            "• E - Use Fireball Skill",
            "",
            "OBJECTIVE:",
            "• Bunuh Semua musuh yang muncul",
            "• Kumpulkan items skill untuk meningkatkan kemampuan", 
            "• Kalahkan bos untuk maju ke level berikutnya", 
            "• Level akan terus bertambah tanpa batas", 
            "• Capai skor tertinggi yang kamu bisa!",
        ]
        
        for i, text in enumerate(controls):
            color = (255, 255, 0) if i == 0 or i == 6 else (255, 255, 255)
            text_surface = controls_font.render(text, True, color)
            self.screen.blit(text_surface, (100, 120 + i * 30))
        
        if self.back_btn:
            self.screen.blit(self.back_btn, self.back_rect)
        else:
            pygame.draw.rect(self.screen, (100, 100, 100), self.back_rect)
    
    def handle_click(self, pos):
        if self.current_screen == "main":
            if self.start_rect.collidepoint(pos):
                return "start_game"
            elif self.howto_rect.collidepoint(pos):
                self.current_screen = "howto"
                return "howto"
            elif self.exit_rect.collidepoint(pos):
                return "exit"
        elif self.current_screen == "howto":
            if self.back_rect.collidepoint(pos):
                self.current_screen = "main"
                return "main_menu"
        return None
    
    def draw(self):
        if self.current_screen == "main":
            self.draw_main_menu()
        elif self.current_screen == "howto":
            self.draw_how_to_play()