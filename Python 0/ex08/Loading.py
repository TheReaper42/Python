import os
import sys


def ft_tqdm(lst: range):
    """
    Generator that mimics tqdm progress bar using yield.
    """
    total = len(lst)
    term_width = os.get_terminal_size().columns
    bar_width = max(10, term_width - 20)

    for i, elem in enumerate(lst, 1):
        filled = int(bar_width * i / total)
        bar = '=' * filled + '>' + ' ' * (bar_width - filled)
        percent = int(i / total * 100)
        sys.stdout.write(f'\r{percent}%|[{bar}]| {i}/{total}')
        sys.stdout.flush()
        yield elem
    print()
