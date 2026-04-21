from PIL import ImageGrab
import os
from datetime import datetime

LAST_SCREENSHOT_PATH = None

def take_screenshot():
    global LAST_SCREENSHOT_PATH

    try:
        os.makedirs("reports/screenshots", exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = f"reports/screenshots/screenshot_{timestamp}.png"

        img = ImageGrab.grab()
        img.save(file_path)

        LAST_SCREENSHOT_PATH = file_path

        return f"✅ Screenshot saved: {file_path}"

    except Exception as e:
        return f"❌ Error: {e}"

def get_last_screenshot():
    return LAST_SCREENSHOT_PATH
