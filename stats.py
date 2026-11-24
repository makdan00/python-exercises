def stats(nums:list[int]) -> list[int, float]:
    smallest = nums[0]
    largest = nums[0]
    total = 0

    if not nums:
        return None

    for num in nums:
        total += num
        if num < smallest:
            smallest = num
        elif num > largest:
            largest = num
        pass
    average = round(total / len(nums), 2)
    
    return [smallest, largest, average]

print(stats([4, 9, 2, 7]) )




