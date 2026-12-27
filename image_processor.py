
from PIL import Image, ImageStat
import numpy as np
from io import BytesIO


def process_image(uploaded_file):

    image = Image.open(
        BytesIO(uploaded_file.getvalue())
    )

    original_format = image.format
    width, height = image.size
    color_mode = image.mode

    rgb_image = image.convert("RGB")

    image_array = np.array(
        rgb_image,
        dtype=np.float32
    )

    grayscale = np.array(
        rgb_image.convert("L"),
        dtype=np.float32
    )

    brightness = float(np.mean(grayscale))
    contrast = float(np.std(grayscale))

    min_intensity = float(np.min(grayscale))
    max_intensity = float(np.max(grayscale))

    aspect_ratio = round(width / height, 3)

    image_size = len(
        uploaded_file.getvalue()
    ) / 1024

    # Technical image indicators only
    result = {
        "format": original_format,
        "width": width,
        "height": height,
        "color_mode": color_mode,
        "brightness": round(brightness, 2),
        "contrast": round(contrast, 2),
        "minimum_intensity": round(min_intensity, 2),
        "maximum_intensity": round(max_intensity, 2),
        "aspect_ratio": aspect_ratio,
        "file_size_kb": round(image_size, 2),
        "preview": rgb_image.copy()
    }

    result["preview"].thumbnail((900, 900))

    return result
