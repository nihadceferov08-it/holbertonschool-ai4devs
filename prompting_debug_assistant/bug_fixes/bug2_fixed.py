def calculate_average(scores):
    """Calculate the average of a list of numeric scores."""
    if not scores:
        return 0
    total = 0
    for score in scores:
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise TypeError(f"Expected numeric score, got {type(score).__name__}")
        total += score
    return total / len(scores)


if __name__ == "__main__":
    assert calculate_average([80, 90, 100]) == 90.0
    assert calculate_average([]) == 0
    try:
        calculate_average([80, "90", 100])
        assert False, "Expected TypeError"
    except TypeError:
        pass
    print("bug2_fixed.py tests passed")
