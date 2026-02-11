import numpy as np


def zoom_image(img_array, start_x=0, start_y=0, size=400):
    """
    Crops the image array to a square of 'size'
    starting from (start_x, start_y)
    Converts the image to grayscale if it's color (RGB).
    Returns a numpy array with shape (size, size, 1)
    """
    try:
        img_array = np.array(img_array, dtype=np.uint8)

        if img_array.ndim == 3 and img_array.shape[2] == 3:
            img_array = (
                0.299 * img_array[:, :, 0] +
                0.587 * img_array[:, :, 1] +
                0.114 * img_array[:, :, 2]
                ).astype(np.uint8)
            img_array = img_array[:, :, np.newaxis]
        elif img_array.ndim == 2:
            img_array = img_array[:, :, np.newaxis]

        end_x = min(start_x + size, img_array.shape[0])
        end_y = min(start_y + size, img_array.shape[1])

        return img_array[start_x:end_x, start_y:end_y, :]

    except Exception as e:
        print(f"Error in zoom_image: {e}")
        return np.array([])
