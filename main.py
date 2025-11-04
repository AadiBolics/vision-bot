# main.py
from game_logic.dino_game import DinoBot

def main():
    try:
        print("Initializing VisionBot...")
        bot = DinoBot()
        bot.start()
    except KeyboardInterrupt:
        print("Bot manually stopped by user.")

if __name__ == "__main__":
    main()