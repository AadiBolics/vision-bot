import pyautogui

pyautogui.PAUSE = 0.1

def press_key(key):
    #Presses a single key on the keyboard.
    pyautogui.press(key)

def move_and_click(x, y, duration=0.2):
    #Moves the mouse to a specific coordinate and performs a left click.
    pyautogui.moveTo(x, y, duration=duration)
    pyautogui.click()