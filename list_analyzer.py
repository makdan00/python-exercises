def list_analyzer(numbers: list) -> str:
    smallest = None
    smallest_index = 0
    largest = None
    largest_index = 0
    total = 0
    for index, num in enumerate(numbers):
        if type(num) != int:
            continue
        if smallest is None or num < smallest:
            smallest = num
            smallest_index = index
        if largest is None or num > largest:
            largest = num
            largest_index = index
        total += num
    average = total / len(numbers)

    numbers_above_average = 0
    for  num in numbers:
        if num > average:
            numbers_above_average += 1

    return (
        f"Smallest: {smallest} (at index {smallest_index})\n"
        f"Largest : {largest} (at index {largest_index})\n"
        f"Total: {total}\n"
        f"Average: {average:.2f}\n"
        f"Numbers above average: {numbers_above_average}"
    )

numbers = [12, 5, 27, 8, 14, 27, 3]
print(list_analyzer(numbers))