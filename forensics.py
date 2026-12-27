import os
from PIL import Image, ImageChops, ImageEnhance


def analyze_image(image_path):
    image = Image.open(image_path)

    width, height = image.size

    if width >= 600 and height >= 600:
        image_quality = "Good"
    else:
        image_quality = "Low"

    suspicious_indicators = []

    if image_quality == "Low":
        suspicious_indicators.append("Low image quality")

    # Create outputs folder
    output_folder = "outputs"
    os.makedirs(output_folder, exist_ok=True)

    # ELA
    ela_image = image.convert("RGB")

    temp_path = os.path.join(
        output_folder,
        "ela_temp.jpg"
    )

    ela_image.save(
        temp_path,
        "JPEG",
        quality=90
    )

    compressed = Image.open(temp_path)

    ela = ImageChops.difference(
        image.convert("RGB"),
        compressed.convert("RGB")
    )

    ela = ImageEnhance.Brightness(ela).enhance(10)

    ela_path = os.path.join(
        output_folder,
        "ela_result.png"
    )

    ela.save(ela_path)

    return {
        "ela_findings": ela_path,
        "image_quality": image_quality,
        "suspicious_indicators": suspicious_indicators
    }