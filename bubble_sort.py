def bubble_sort(nums, descending=False):

    n = len(nums)

    comparisons = 0
    swaps = 0

    for i in range(n - 1):

        swapped = False

        for j in range(n - 1 - i):

            comparisons += 1

            if descending:

                condition = nums[j] < nums[j + 1]

            else:

                condition = nums[j] > nums[j + 1]

            if condition:

                nums[j], nums[j + 1] = nums[j + 1], nums[j]

                swaps += 1
                swapped = True

        if not swapped:
            break

    return nums, comparisons, swaps


# Tests
test_cases = [
    [5, 1, 4, 2, 8],
    [1, 2, 3, 4, 5],
    [],
    [5, 4, 3, 2, 1],
    [7],
    [3, 3, 2, 2, 1]
]

for nums in test_cases:

    result = bubble_sort(nums.copy())

    print("Sorted:", result[0])
    print("Comparisons:", result[1])
    print("Swaps:", result[2])
    print()


# Compare best case and worst case
already_sorted = [1, 2, 3, 4, 5]
reverse_sorted = [5, 4, 3, 2, 1]

best = bubble_sort(already_sorted)
worst = bubble_sort(reverse_sorted)

print("Already sorted comparisons:", best[1])
print("Reverse sorted comparisons:", worst[1])


# Bonus: Descending order
print(bubble_sort([1, 5, 3, 2, 4], descending=True))