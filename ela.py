import io
from PIL import Image, ImageChops, ImageEnhance


def ela_image(image, quality=90):
    """
    Perform Error Level Analysis (ELA) on an image safely in memory.
    """
    try:
        original = image.convert("RGB")

        # Process entirely in memory using a byte buffer
        temp_file = io.BytesIO()
        original.save(temp_file, "JPEG", quality=quality)
        temp_file.seek(0)

        recompressed = Image.open(temp_file)

        # Calculate absolute pixel difference
        diff = ImageChops.difference(original, recompressed)

        # Rescale brightness based on the maximum difference found
        extrema = diff.getextrema()
        max_diff = max([ex[1] for ex in extrema])

        if max_diff == 0:
            max_diff = 1

        scale = 255.0 / max_diff
        diff = ImageEnhance.Brightness(diff).enhance(scale)

        return diff
    except Exception:
        return None