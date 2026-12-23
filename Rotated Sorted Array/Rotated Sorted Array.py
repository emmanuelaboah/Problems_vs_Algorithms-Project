def rotated_array_search(input_list, number):
    """Find a value in a rotated ascending array of distinct numbers."""
    left, right = 0, len(input_list) - 1
    while left <= right:
        mid = (left + right) // 2
        value = input_list[mid]
        if value == number:
            return mid
        if input_list[left] <= value:
            if input_list[left] <= number < value:
                right = mid - 1
            else:
                left = mid + 1
        elif value < number <= input_list[right]:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def linear_search(input_list, number):
    for index, value in enumerate(input_list):
        if value == number:
            return index
    return -1


if __name__ == "__main__":
    assert rotated_array_search([], 1) == -1
    for size in range(1, 33):
        values = list(range(size))
        for offset in range(size):
            rotated = values[offset:] + values[:offset]
            for target in range(-1, size + 1):
                assert rotated_array_search(rotated, target) == linear_search(rotated, target)
    print("Rotated search checks passed")
