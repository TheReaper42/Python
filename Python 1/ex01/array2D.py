def slice_me(family: list, start: int, end: int) -> list:
    """
    Takes a 2D list, prints its shape, and returns a sliced version of it
    based on start and end indexes.
    """

    try:
        assert isinstance(family, list), "family must be a list"
        assert family, "fa,ily must not be empty"
        assert all(isinstance(row, list) for row in family), \
            "family must a 2D list"

        row_length = len(family[0])
        assert all(len(row) == row_length for row in family), \
            "all rows must have the same size"

        assert isinstance(start, int), "start must be an int"
        assert isinstance(end, int), "end must be an int"

        print(f"My shape is : ({len(family)}, {row_length})")

        new_family = family[start:end]

        print(f"My new shape is : ({len(new_family)}, {row_length})")

    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []

    return new_family
