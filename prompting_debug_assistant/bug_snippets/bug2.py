def calculate_average(scores):
    """Calculate the average of a list of numeric scores."""
    total = 0
    for score in scores:
        total += score
    # Bug: does not handle empty list (ZeroDivisionError)
    # or string elements (TypeError)
    return total / len(scores)


if __name__ == "__main__":
    print("Average 1:", calculate_average([80, 90, 100]))
    print("Average 2:", calculate_average([]))
    print("Average 3:", calculate_average([80, "90", 100]))
