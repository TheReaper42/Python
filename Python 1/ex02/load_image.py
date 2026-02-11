from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """
    Loads an image from the given path,
    prints its format, and returns its pixels as RGB array.
    Supports at least JPG and JPEG.
    """
    try:
        img = Image.open(path)

        if img.format not in ("JPEG", "JPG"):
            raise ValueError("Wrong format. Only JPG/JPEG allowed.")

        img_array = np.array(img)
        print(f"The shape of image is: {img_array.shape}")

        return img_array

    except FileNotFoundError:
        print(f"Error: File not found -> {path}")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error: Cannot load image -> {e}")
