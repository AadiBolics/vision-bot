VisionBot: A Computer Vision Automation Engine
VisionBot is a Python-based automation engine designed to analyze real-time screen content and execute programmatic inputs. This implementation is configured to play the chrome://dino web game, demonstrating autonomous decision-making by identifying and reacting to on-screen obstacles.

The core of the project is a modular framework that separates visual processing, input control, and decision-making logic.

Key Features
High-Performance Capture: Utilizes the mss library for efficient, low-latency screen grabbing.

Object Detection: Employs OpenCV's template matching (cv2.matchTemplate) to reliably identify in-game obstacles.

Predictive Logic: Implements a "trigger line" mechanism, allowing the bot to make decisions based on obstacle proximity rather than simple detection. This enables it to adapt to increasing game speeds.

Modular Architecture: Core components (Vision, Control, Game Logic) are decoupled for maintainability and extensibility.

Technology Stack
Python 3.x

OpenCV-Python (cv2)

MSS

PyAutoGUI

Project Structure
The project is organized into three main modules:

main.py: The main entry point that initializes and orchestrates the bot.

vision.py: A dedicated module handling all screen capture and image processing tasks.

controller.py: An abstraction layer for all programmatic mouse and keyboard controls.

game_logic/dino_game.py: The specific class containing the game rules and decision-making logic for the Dino game.

