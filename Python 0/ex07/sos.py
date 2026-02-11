import sys


def main():
    """
    Main function:
    Takes a string, converts it into morse code and print it out
    """
    try:
        assert len(sys.argv) == 2, "the arguments are bad"
        NESTED_MORSE = {
            "A": ".-",
            "B": "-...",
            "C": "-.-.",
            "D": "-..",
            "E": ".",
            "F": "..-.",
            "G": "--.",
            "H": "....",
            "I": "..",
            "J": ".---",
            "K": "-.-",
            "L": ".-..",
            "M": "--",
            "N": "-.",
            "O": "---",
            "P": ".--.",
            "Q": "--.-",
            "R": ".-.",
            "S": "...",
            "T": "-",
            "U": "..-",
            "V": "...-",
            "W": ".--",
            "X": "-..-",
            "Y": "-.--",
            "Z": "--..",

            "0": "-----",
            "1": ".----",
            "2": "..---",
            "3": "...--",
            "4": "....-",
            "5": ".....",
            "6": "-....",
            "7": "--...",
            "8": "---..",
            "9": "----.",

            " ": "/"
            }

        text = sys.argv[1]

        for x in text:
            if x.upper() not in NESTED_MORSE:
                raise ValueError

        morse_list = [NESTED_MORSE[x.upper()] for x in text]

        print(' '.join(morse_list))

    except (AssertionError, ValueError):
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()
