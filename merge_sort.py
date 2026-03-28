def merge_sort(arr):
    """
    Merge sort algorithm.
    
    Args:
        arr: List of comparable elements.
    
    Returns:
        Sorted list in ascending order.
    """
    if len(arr) <= 1:
        return arr.copy()
    
    # Divide the array into two halves
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Merge the sorted halves
    return _merge(left, right)


def _merge(left, right):
    """
    Merge two sorted lists into one sorted list.
    """
    merged = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    
    # Append remaining elements
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged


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
        sorted_arr = merge_sort(test)
        expected = sorted(test)
        
        if sorted_arr == expected:
            print(f"Test {i + 1} passed: {original} -> {sorted_arr}")
        else:
            print(f"Test {i + 1} failed: {original} -> {sorted_arr}, expected {expected}")