def quick_sort(arr):
    """
    Quick sort algorithm using in-place partitioning.
    
    Args:
        arr: List of comparable elements.
    
    Returns:
        Sorted list in ascending order.
    """
    # Make a copy to avoid modifying the original list
    arr = arr.copy()
    
    def _quick_sort(left, right):
        if left >= right:
            return
        
        # Choose middle element as pivot
        pivot_idx = (left + right) // 2
        pivot_val = arr[pivot_idx]
        
        # Move pivot to the end
        arr[pivot_idx], arr[right] = arr[right], arr[pivot_idx]
        
        # Partition
        store_idx = left
        for i in range(left, right):
            if arr[i] < pivot_val:
                arr[store_idx], arr[i] = arr[i], arr[store_idx]
                store_idx += 1
        
        # Move pivot to its final position
        arr[store_idx], arr[right] = arr[right], arr[store_idx]
        
        # Recursively sort partitions
        _quick_sort(left, store_idx - 1)
        _quick_sort(store_idx + 1, right)
    
    if arr:
        _quick_sort(0, len(arr) - 1)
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
        sorted_arr = quick_sort(test)
        expected = sorted(test)
        
        if sorted_arr == expected:
            print(f"Test {i + 1} passed: {original} -> {sorted_arr}")
        else:
            print(f"Test {i + 1} failed: {original} -> {sorted_arr}, expected {expected}")