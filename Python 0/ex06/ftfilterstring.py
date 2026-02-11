import sys
from ft_filter import ft_filter


def filter_words(string, number):
    """
    Return a list of words from string
    that have a length greater than number.
    """
    words = string.split()
    return [word for word in ft_filter(lambda w: len(w) > number, words)]


def main():
    """
    Main function: checks arguments and prints filtered words.
    """
    try:
        assert len(sys.argv) == 3, "the arguments are bad"

        string = sys.argv[1]
        number = int(sys.argv[2])

        result = filter_words(string, number)
        print(result)

    except (AssertionError, ValueError):
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()
