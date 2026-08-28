import pygame
import sys
from game import Game
from menu import MainMenu

def main():
    pygame.init()
    
    # Screen setup
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("BANG PLISS ACC LAH TA KU :(")
    
    clock = pygame.time.Clock()
    
    # State management
    menu = MainMenu(screen)
    game = None
    current_state = "menu"
    
   
    running = True
    
   
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if current_state == "menu":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    result = menu.handle_click(event.pos)
                    if result == "start_game":
                        
                        game = Game(screen)
                        current_state = "game"
                        print("Game started!")
                    elif result == "exit":
                        running = False
                
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        game = Game(screen)
                        current_state = "game"
                        print("Game started with ENTER!")
                    elif event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_h:
                        menu.current_screen = "howto"
                        
            elif current_state == "game":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                  
                    current_state = "menu"
                    game = None
                    print("Game stopped, back to menu")
                    
                
                if game:
                    game.handle_events(event)
        
      
        if current_state == "menu":
            menu.draw()
            
        elif current_state == "game":
            if game:
                try:
                    game.update()
                    game.render()
                except Exception as e:
                    print(f"Game error: {e}")
                    import traceback
                    traceback.print_exc()
                    current_state = "menu"
                    game = None
        
        
        pygame.display.flip()
        clock.tick(60)
   
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()