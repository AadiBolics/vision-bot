# vision.py
import cv2
import mss
import numpy as np

# Best Practice: Create a single mss instance and reuse it.
# This is much faster than creating a new one each time.
sct = mss.mss()

def capture_screen(region):
    """
    Captures a specific region of the screen and returns it as an OpenCV image.

    Args:
        region (dict): A dictionary with keys 'top', 'left', 'width', 'height'
                       defining the area of the screen to capture.

    Returns:
        numpy.ndarray: The captured screen area as an OpenCV image (in BGR format).
    """
    # 1. Grab the raw pixel data from the screen.
    # The result of .grab() is an MSS "Screeshot" object.
    sct_img = sct.grab(region)

    # 2. Convert this to a format OpenCV can understand: a NumPy array.
    # np.array() is the fastest way to do this.
    img = np.array(sct_img)

    # 3. Convert the color format.
    # mss captures in BGRA (Blue, Green, Red, Alpha/transparency).
    # OpenCV's standard is BGR. We drop the Alpha channel as it's not needed
    # for template matching and this conversion makes it compatible.
    return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

# vision.py
# (Add this function below your existing capture_screen function)

def find_template(screen_image, template_path, threshold=0.8):
    """
    Finds a template image within a larger screen image.

    Args:
        screen_image (numpy.ndarray): The OpenCV image of the screen.
        template_path (str): The file path to the template image.
        threshold (float): The confidence level required for a match (0.0 to 1.0).

    Returns:
        tuple: The (x, y) coordinates of the center of the match, or None if not found.
    """
    # Best Practice: Convert both images to grayscale for faster and more reliable matching.
    screen_gray = cv2.cvtColor(screen_image, cv2.COLOR_BGR2GRAY)
    template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
    
    if template is None:
        raise FileNotFoundError(f"Template image not found at {template_path}")

    # Get the width and height of the template
    w, h = template.shape[::-1]

    # Perform the template matching
    # TM_CCOEFF_NORMED is a reliable method that gives a score between -1.0 and 1.0
    res = cv2.matchTemplate(screen_gray, template, cv2.TM_CCOEFF_NORMED)
    
    # Find the location with the highest correlation score
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

    # If the best match score is above our threshold, we consider it a success
    if max_val >= threshold:
        # The top-left corner of the match
        top_left = max_loc
        # Calculate the center of the found template
        center_x = top_left[0] + w // 2
        center_y = top_left[1] + h // 2
        return (center_x, center_y)
        
    return None # Return None if no match was found