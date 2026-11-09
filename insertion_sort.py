def insertion_sort(nums):
    comparisons = 0
    shifts = 0

    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1

        while j >= 0:
            comparisons += 1

            if nums[j] > key:
                nums[j + 1] = nums[j]
                shifts += 1
                j -= 1
            else:
                break

        nums[j + 1] = key

    return comparisons, shifts

 # test
examples = [[5, 2, 4, 1],
             [1, 2, 3, 4],
             [4, 3, 2, 1],
             [] 
 ]

for nums in examples:
    print(insertion_sort(nums))

