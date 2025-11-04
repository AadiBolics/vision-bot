# game_logic/dino_game.py
import vision
import controller
import time

class DinoBot:
    def __init__(self):
        # Your coordinates and assets
        self.decision_zone = {'top': 550, 'left': 730, 'width': 440, 'height': 200}
        
        self.obstacle_templates = [
            'assets/dino_cactus_small.png',
            'assets/dino_cactus_large.png',
            'assets/dino_two_cactus.png',
            'assets/dino_three_cactus.png',
            'assets/dino_four_cactus.png',
            'assets/dino_cactus_medium.png',
            'assets/dino_four_cactus_large.png',
            'assets/dino_bird.png'
        ]
        
        self.is_running = False

    def start(self):
        self.is_running = True
        print("DinoBot starting in 3 seconds... Switch to the game window!")
        time.sleep(3)
        self.run()

    def stop(self):
        self.is_running = False
        print("DinoBot stopped.")

    def run(self):
        print("Bot is running (Reactive Logic)...")
        while self.is_running:
            screen = vision.capture_screen(self.decision_zone)

            for template in self.obstacle_templates:
                coords = vision.find_template(screen, template, threshold=0.5)
                
                # --- PREVIOUS (REACTIVE) LOGIC ---
                # If an obstacle is found ANYWHERE, jump.
                if coords:
                    controller.press_key('space')
                    print(f"Obstacle detected ({template})! Jumping.")
                    
                    # A brief pause to prevent multiple jumps for the same obstacle
                    time.sleep(0.1) 
                    
                    # Stop checking for other templates in this frame
                    break