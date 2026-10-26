def find_duplicates(numbers):
    if not numbers:
        return f"[] (empty llist)"
    num_dict = {}
    for num in numbers:
        num_dict[num] = num_dict.get(num, 0) + 1
    result = [key for key, value in num_dict.items() if value > 1]
    if not result:
        return f"{result} (no duplicates)"
    return result 


input_1 = [1, 2, 3, 2, 4, 5, 1]
input_2 = [4, 4, 4, 4]
input_3 = [1, 2, 3, 4]
input_4 = [10, 20, 10, 30, 20]

print(find_duplicates(input_1))
print(find_duplicates(input_2))
print(find_duplicates(input_3))
print(find_duplicates(input_4))