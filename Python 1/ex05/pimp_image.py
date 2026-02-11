def ft_invert(array):
    """
    Inverts the color of the image received.
    """
    return 255 - array


def ft_red(array):
    """
    Keeps only the red channel.
    """
    result = array.copy()
    result[:, :, 1] = result[:, :, 1] * 0
    result[:, :, 2] = result[:, :, 2] * 0
    return result


def ft_green(array):
    """
    Keeps only the green channel.
    """
    result = array.copy()
    result[:, :, 0] = result[:, :, 0] - result[:, :, 0]
    result[:, :, 2] = result[:, :, 2] - result[:, :, 2]
    return result


def ft_blue(array):
    """
    Keeps only the blue channel.
    """
    result = array.copy()
    result[:, :, 0] = 0
    result[:, :, 1] = 0
    return result


def ft_grey(array):
    """
    Converts the image to grey scale.
    """
    grey = (
        array[:, :, 0] / 3 +
        array[:, :, 1] / 3 +
        array[:, :, 2] / 3
    )
    result = array.copy()
    result[:, :, 0] = grey
    result[:, :, 1] = grey
    result[:, :, 2] = grey
    return result
