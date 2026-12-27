def lin_search(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            return i
    return -1

print(lin_search([1, 2, 3, 4, 5], 3))  # Output: 2
print(lin_search([1, 2, 3, 4, 5], 6))  # Output: -1
print(lin_search([1, 2, 3, 4, 5], 1))  # Output: 0
print(lin_search([1, 2, 3, 4, 5], 5))  # Output: 4

print(lin_search([1, 4, 5,6,2,3,5], 5))  # Output: 4
