def bubble_sort(arr):
    """
    Bubble sort algorithm.
    
    Args:
        arr: List of comparable elements.
    
    Returns:
        Sorted list in ascending order.
    """
    n = len(arr)
    # Make a copy to avoid modifying the original list
    arr = arr.copy()
    
    for i in range(n):
        # Flag to detect early completion
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no swaps occurred, array is already sorted
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    # Test cases
    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 8, 12, 1, 7],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3],
        [],
    ]
    
    for i, test in enumerate(test_cases):
        original = test.copy()
        sorted_arr = bubble_sort(test)
        expected = sorted(test)
        
        if sorted_arr == expected:
            print(f"Test {i + 1} passed: {original} -> {sorted_arr}")
        else:
            print(f"Test {i + 1} failed: {original} -> {sorted_arr}, expected {expected}")