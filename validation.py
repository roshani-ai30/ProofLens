import os
from PIL import Image


def validate_screenshot(image_path):
    if not os.path.exists(image_path):
        return False

    try:
        image = Image.open(image_path)
        image.verify()
        return True

    except Exception:
        return False