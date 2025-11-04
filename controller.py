# controller.py
import pyautogui

# Set a short pause after each pyautogui call for reliability
pyautogui.PAUSE = 0.1

def press_key(key):
    """
    Presses a single key on the keyboard.
    Example: press_key('space')
    """
    pyautogui.press(key)

def move_and_click(x, y, duration=0.2):
    """
    Moves the mouse to a specific coordinate and performs a left click.
    The 'duration' makes the mouse movement feel more natural.
    """
    pyautogui.moveTo(x, y, duration=duration)
    pyautogui.click()