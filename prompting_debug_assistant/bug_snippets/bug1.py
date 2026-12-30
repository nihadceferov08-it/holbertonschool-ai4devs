def get_last_n_items(items, n):
    """Return the last n items of a list."""
    if n <= 0:
        return []
    result = []
    # Bug: starts one index too early (off-by-one error)
    start_index = len(items) - n - 1
    for i in range(start_index, len(items)):
        result.append(items[i])
    return result


if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    print("Last 2 items:", get_last_n_items(data, 2))
    print("Last 5 items:", get_last_n_items(data, 5))
