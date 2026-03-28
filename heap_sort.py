def heap_sort(arr):
    """
    Heap sort algorithm using max-heap.
    
    Args:
        arr: List of comparable elements.
    
    Returns:
        Sorted list in ascending order.
    """
    # Make a copy to avoid modifying the original list
    arr = arr.copy()
    
    def _heapify(n, i):
        """Heapify subtree rooted at index i."""
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        
        if left < n and arr[left] > arr[largest]:
            largest = left
        
        if right < n and arr[right] > arr[largest]:
            largest = right
        
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            _heapify(n, largest)
    
    n = len(arr)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        _heapify(n, i)
    
    # Extract elements from heap
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]  # Move current root to end
        _heapify(i, 0)  # Heapify reduced heap
    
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
        sorted_arr = heap_sort(test)
        expected = sorted(test)
        
        if sorted_arr == expected:
            print(f"Test {i + 1} passed: {original} -> {sorted_arr}")
        else:
            print(f"Test {i + 1} failed: {original} -> {sorted_arr}, expected {expected}")