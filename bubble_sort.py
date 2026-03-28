def bubble_sort(arr):
    """
    Optimized bubble sort algorithm with bidirectional passes (cocktail shaker sort).
    
    This implementation improves on the standard bubble sort by:
    1. Alternating direction (left-to-right then right-to-left)
    2. Early termination when no swaps occur
    3. Adaptive shrinking of the range to sort
    
    Args:
        arr: List of comparable elements.
    
    Returns:
        Sorted list in ascending order.
    """
    # Make a copy to avoid modifying the original list
    arr = arr.copy()
    n = len(arr)
    
    if n <= 1:
        return arr
    
    left = 0
    right = n - 1
    swapped = True
    
    while swapped:
        swapped = False
        
        # Forward pass (left to right)
        for i in range(left, right):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        
        # If no swaps, array is sorted
        if not swapped:
            break
        
        # Move right boundary leftward
        right -= 1
        swapped = False
        
        # Backward pass (right to left)
        for i in range(right, left, -1):
            if arr[i - 1] > arr[i]:
                arr[i - 1], arr[i] = arr[i], arr[i - 1]
                swapped = True
        
        # Move left boundary rightward
        left += 1
    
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