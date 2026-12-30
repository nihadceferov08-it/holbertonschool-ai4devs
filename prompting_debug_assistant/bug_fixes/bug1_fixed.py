def get_last_n_items(items, n):
    """Return the last n items of a list."""
    if n <= 0 or not items:
        return []
    start_index = max(0, len(items) - n)
    result = []
    for i in range(start_index, len(items)):
        result.append(items[i])
    return result


if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    assert get_last_n_items(data, 2) == [40, 50]
    assert get_last_n_items(data, 5) == [10, 20, 30, 40, 50]
    assert get_last_n_items(data, 0) == []
    print("bug1_fixed.py tests passed")
