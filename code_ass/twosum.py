def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}

    for i in range(len(nums)):
        current = nums[i]
        needed = target - current

        if needed in seen:
            return [seen[needed], i]

        seen[current] = i

    return []


numbers = [2, 7, 11, 15]
target = 9

result = two_sum(numbers, target)

print(result)