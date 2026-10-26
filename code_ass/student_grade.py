
students = [
    {"name": "Sam", "scores": [80, 90]},
    {"name": "David", "scores": [55, 60]}
]

"""
Expected Output
Sam → Average: 85.00 → Grade: A
David → Average: 57.50 → Grade: C

"""

def calculate_average(scores):
    total = 0 
    for score in scores:
        total += score
    return total / len(scores)

def grade_for(avg):
    if avg >= 70:
        return "A"
    elif avg >= 0:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 45:
        return "D"
    elif avg >= 40:
        return "E"
    else:
        return "F"

def generate_result(student):
    name = student["name"]
    average = calculate_average(student["scores"])
    grade = grade_for(average)
    return (name, average, grade)

results = list(map(generate_result, students))

passed_students = list(filter( lambda result : result[2] == "A" or result[2] == "B" or result[2] == "C", results))

highest = results[0]
lowest = results[0]

for result in results:
    if result[1] > highest[1]:
        highest = result
    if result[1] < lowest[1]:
        lowest = result

for name, average, grade in results:
    print(f"{name} → Average: {average:.2f} → Grade: {grade}")

print("\nPassed students")
for name, average, grade in passed_students:
    print(name)


print(f"\nHighest: {highest[0]} → {highest[1]:.2f}")
print(f"\nLowest: {lowest[0]} → {lowest[1]:.2f}")