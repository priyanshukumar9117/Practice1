def selectio_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

print(selectio_sort([64, 25, 12, 22, 11]))  # Output: [11, 12, 22, 25, 64]
print(selectio_sort([5, 2, 9, 1, 5, 6]))  # Output: [1, 2, 5, 5, 6, 9]
print(selectio_sort([3, 0, -1, 8, 7]))  # Output: [-1, 0, 3, 7, 8]