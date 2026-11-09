def max_subarray_brute(nums):

    if len(nums) == 0:
        return 0, -1, -1

    best_sum = nums[0]
    best_start = 0
    best_end = 0

    for start in range(len(nums)):

        current_sum = 0

        for end in range(start, len(nums)):

            current_sum += nums[end]

            if current_sum > best_sum:
                best_sum = current_sum
                best_start = start
                best_end = end

    return best_sum, best_start, best_end


def max_subarray_fast(nums):

    if len(nums) == 0:
        return 0, -1, -1

    current_sum = nums[0]
    best_sum = nums[0]

    current_start = 0
    best_start = 0
    best_end = 0

    for i in range(1, len(nums)):

        if nums[i] > current_sum + nums[i]:
            current_sum = nums[i]
            current_start = i

        else:
            current_sum += nums[i]

        if current_sum > best_sum:
            best_sum = current_sum
            best_start = current_start
            best_end = i

    return best_sum, best_start, best_end


# Tests
test_cases = [
    [-2, 1, -3, 4, -1, 2, 1, -5, 4],
    [5],
    [-3, -1, -2],
    [1, 2, 3, 4],
    [],
    [-5, -2, -8],
    [0, 0, 0]
]

for nums in test_cases:

    brute = max_subarray_brute(nums)
    fast = max_subarray_fast(nums)

    print("Input:", nums)
    print("Brute Force:", brute)
    print("Fast:", fast)
    print("Match:", brute == fast)
    print()