def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """
    Calculate BMI values from height and weight lists.
    Returns a list of BMI values or an empty list on error.
    """
    if not isinstance(height, list) or not isinstance(weight, list):
        return []
    if len(height) != len(weight):
        return []

    bmi = []
    for h, w in zip(height, weight):
        if not isinstance(h, (int, float)) or not isinstance(w, (int, float)):
            return []
        if h <= 0:
            return []
        bmi.append(w / (h ** 2))
    return bmi


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """
    Return a list of booleans indicating whether BMI values exceed the limit.
    """
    if not isinstance(bmi, list) or not isinstance(limit, int):
        return []

    result = []
    for value in bmi:
        if not isinstance(value, (int, float)):
            return []
        result.append(value > limit)
    return result
