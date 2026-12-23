def get_min_max(ints):
    """Return both extrema in one pass, or None for an empty input."""
    values = iter(ints)
    try:
        smallest = largest = next(values)
    except StopIteration:
        return None
    for value in values:
        if value < smallest:
            smallest = value
        elif value > largest:
            largest = value
    return smallest, largest


if __name__ == "__main__":
    assert get_min_max([]) is None
    assert get_min_max([0]) == (0, 0)
    assert get_min_max([3, -1, 9, -1, 0]) == (-1, 9)
    assert get_min_max(list(range(10))) == (0, 9)
    assert get_min_max(iter([2, -3, 4])) == (-3, 4)
    print("Min/max checks passed")
