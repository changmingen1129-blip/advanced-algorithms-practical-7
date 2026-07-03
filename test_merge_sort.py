from merge_sort import merge_sort


def run_tests():
    test_cases = [
        ([38, 27, 43, 3, 9, 82, 10], [3, 9, 10, 27, 38, 43, 82]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([4, 2, 4, 1, 2], [1, 2, 2, 4, 4]),
        ([7], [7]),
        ([], []),
    ]

    for number, (values, expected) in enumerate(test_cases, start=1):
        result = merge_sort(values)
        assert result == expected, (
            f"Test {number} failed: expected {expected}, got {result}"
        )
        print(f"Test {number}: PASS")

    print("All Merge Sort tests passed successfully.")


if __name__ == "__main__":
    run_tests()
