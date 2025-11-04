# main.py
from game_logic.dino_game import DinoBot

def main():
    """
    This is the main entry point for the VisionBot.
    It creates and starts the DinoBot.
    """
    try:
        print("Initializing VisionBot...")
        bot = DinoBot()
        bot.start()
    except KeyboardInterrupt:
        print("Bot manually stopped by user.")

if __name__ == "__main__":
    main()