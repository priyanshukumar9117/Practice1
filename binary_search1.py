def bin_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

print(bin_search([1, 2, 3, 4, 5], 3))  # Output: 2
print(bin_search([1, 2, 3, 4, 5], 6))  # Output: -1
print(bin_search([1, 2, 3, 4, 5], 1))  # Output: 0
print(bin_search([1, 2, 3, 4, 5], 5))  # Output: 4


# Binary search only perform on sorted array. So, if we try to search for an element in 
# an unsorted array, it may not return the correct index or may return -1 even if the 
# element is present in the array.
