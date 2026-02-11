def square(x):
    """
    Returns the square of a number.
    """
    return x * x


def pow(x):
    """
    Returns the exponentiation of a number by itself.
    """
    return x ** x


def outer(x, function):
    """
    Creates a closure that applies a function repeatedly to a value.

    Each call to the returned function applies the given function
    one additional time to the previous result.
    """
    count = 0
    value = x

    def inner():
        """
        Applies the stored function to the value and returns the result.

        The function keeps track of how many times it has been called
        and updates the value accordingly.
        """
        nonlocal count, value
        value = function(value)
        count += 1
        return value

    return inner
