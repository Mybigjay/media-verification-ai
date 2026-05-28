import io
from PIL import Image, ImageChops, ImageEnhance


def ela_image(image, quality=90):
    """
    Computes Error Level Analysis by saving at a specific JPEG quality
    and measuring the absolute pixel delta.
    """
    if image.mode != "RGB":
        image = image.convert("RGB")

    # Save image to a memory buffer at specified scale quality
    ram_buffer = io.BytesIO()
    image.save(ram_buffer, "JPEG", quality=quality)
    ram_buffer.seek(0)

    # Read back recompressed asset and compute matrix difference
    recompressed = Image.open(ram_buffer)
    diff = ImageChops.difference(image, recompressed)

    # Scale up pixel deltas to maximize structural visual contrast
    extrema = diff.getextrema()
    max_diff = max([ex[1] for ex in extrema])
    scale = 255.0 / max_diff if max_diff != 0 else 1

    diff = ImageEnhance.Brightness(diff).enhance(scale)
    return diff