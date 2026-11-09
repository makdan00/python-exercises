def pascal_rows(n):

    if n <= 0:
        return []

    triangle = []

    for i in range(n):

        current_row = []

        for j in range(i + 1):

            if j == 0 or j == i:
                current_row.append(1)

            else:
                value = triangle[i - 1][j - 1] + triangle[i - 1][j]
                current_row.append(value)

        triangle.append(current_row)

    return triangle


# Print triangle
def print_pascal_triangle(n):

    triangle = pascal_rows(n)

    for i in range(len(triangle)):

        spaces = " " * (n - i - 1)

        row = ""

        for number in triangle[i]:
            row += str(number) + " "

        print(spaces + row)


# Tests
print(pascal_rows(5))
print(pascal_rows(1))
print(pascal_rows(0))

print("\nPascal's Triangle:")
print_pascal_triangle(5)


# Bonus: Return only row k
def pascal_row(k):

    if k < 0:
        return []

    row = [1]

    for i in range(k):

        new_row = [1]

        for j in range(len(row) - 1):

            new_row.append(row[j] + row[j + 1])

        new_row.append(1)

        row = new_row

    return row


print("\nIndividual Rows:")

for k in range(6):
    print(k, pascal_row(k))