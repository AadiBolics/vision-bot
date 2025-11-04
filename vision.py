import cv2
import mss
import numpy as np

sct = mss.mss()

def capture_screen(region):
    #Captures a specific region of the screen and returns it as an OpenCV image.
    sct_img = sct.grab(region)

    img = np.array(sct_img)
    return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

def find_template(screen_image, template_path, threshold=0.8):
    #Finds a template image within a larger screen image.
    screen_gray = cv2.cvtColor(screen_image, cv2.COLOR_BGR2GRAY)
    template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
    
    if template is None:
        raise FileNotFoundError(f"Template image not found at {template_path}")

    w, h = template.shape[::-1]

    res = cv2.matchTemplate(screen_gray, template, cv2.TM_CCOEFF_NORMED)
    
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

    if max_val >= threshold:
        top_left = max_loc
        center_x = top_left[0] + w // 2
        center_y = top_left[1] + h // 2
        return (center_x, center_y)
        
    return None 