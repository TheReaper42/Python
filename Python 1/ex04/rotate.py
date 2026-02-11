import matplotlib.pyplot as plt
from load_image import ft_load
from zoom import zoom_image
import numpy as np


def ft_transpose(matrix):
    """
    Transpose a 2D list
    """
    return [
        [matrix[i][j] for i in range(len(matrix))]
        for j in range(len(matrix[0]))
    ]


def main():
    try:
        img = ft_load("../animal.jpeg")
        cropped = zoom_image(img, 100, 400, 500)

        print(f"The shape of image is: {cropped.shape}")
        print(cropped)

        cropped = cropped[:, :, 0]

        transposed = np.array(ft_transpose(cropped.tolist()))

        print(f"New shape after Transpose: ({len(transposed)}, \
              {len(transposed[0])})")
        print(transposed)

        plt.imshow(transposed, cmap="gray")
        plt.show()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
