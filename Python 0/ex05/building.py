import sys
import string


def count_text_stats(text: str) -> dict:
    """
    Count different types of characters in the given text.
    Returns a dictionary with counts of:
    - uppercase letters
    - lowercase letters
    - digits
    - spaces
    - punctuation
    """
    stats = {
        "upper": 0,
        "lower": 0,
        "digits": 0,
        "spaces": 0,
        "punctuation": 0
    }

    for char in text:
        if char.isupper():
            stats["upper"] += 1
        elif char.islower():
            stats["lower"] += 1
        elif char.isdigit():
            stats["digits"] += 1
        elif char.isspace():
            stats["spaces"] += 1
        elif char in string.punctuation:
            stats["punctuation"] += 1

    return stats


def main():
    try:
        if len(sys.argv) > 2:
            raise AssertionError

        if len(sys.argv) == 2:
            text = sys.argv[1]
        else:
            text = input("What is the text to count?\n")

        stats = count_text_stats(text)

        print(f"The text contains {len(text)} characters:")
        print(f"{stats['upper']} upper letters")
        print(f"{stats['lower']} lower letters")
        print(f"{stats['punctuation']} punctuation marks")
        print(f"{stats['spaces']} spaces")
        print(f"{stats['digits']} digits")

    except AssertionError:
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()
