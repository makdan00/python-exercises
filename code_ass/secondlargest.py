def step(largest, second_largest, x):
    if largest is None:
        largest = x

    elif x > largest:
        second_largest = largest
        largest = x

    elif x != largest and (second_largest is None or x > second_largest):
        second_largest = x

    return largest, second_largest


def second_largest(nums: list[int]) -> int:
    largest = None
    second_largest = None

    for x in nums:
        largest, second_largest = step(largest, second_largest, x)

    return second_largest


numbers = [10, 5, 8, 20, 15]

result = second_largest(numbers)

print(result)