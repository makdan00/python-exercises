def binary_search(nums, target):
    low = 0
    high = len(nums) - 1
    result = -1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2

        comparisons += 1

        if nums[mid] == target:
            result = mid
            high = mid - 1

        else:
            comparisons += 1

            if nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1

    return result, comparisons


# Recursive version
def binary_search_recursive(nums, target):

    def search(low, high, result, comparisons):

        if low > high:
            return result, comparisons

        mid = (low + high) // 2
        comparisons += 1

        if nums[mid] == target:
            return search(low, mid - 1, mid, comparisons)

        comparisons += 1

        if nums[mid] < target:
            return search(mid + 1, high, result, comparisons)

        return search(low, mid - 1, result, comparisons)

    return search(0, len(nums) - 1, -1, 0)


# Tests
test_cases = [
    ([1, 3, 3, 3, 5, 8], 3),
    ([1, 3, 5, 8], 4),
    ([], 7),
    ([2, 2, 2, 2], 2),
    ([1, 2, 3, 4, 5], 5),
    ([7], 7)
]

for nums, target in test_cases:
    print("Iterative:", binary_search(nums, target))
    print("Recursive:", binary_search_recursive(nums, target))
    print()