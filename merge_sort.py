def merge(left, right):
    """Combine two sorted lists into one sorted list."""
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def merge_sort(values):
    """Return a new list containing the values in ascending order."""
    if len(values) <= 1:
        return values.copy()

    middle = len(values) // 2
    left_half = merge_sort(values[:middle])
    right_half = merge_sort(values[middle:])
    return merge(left_half, right_half)


def main():
    numbers = [38, 27, 43, 3, 9, 82, 10]
    print("Original list:", numbers)
    sorted_numbers = merge_sort(numbers)
    print("Sorted list:  ", sorted_numbers)


if __name__ == "__main__":
    main()
