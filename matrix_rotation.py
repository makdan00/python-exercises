matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

N = len(matrix)

# Step 1: Transpose the matrix.
i = 0

while i < N:
    j = i + 1

    while j < N:
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        j += 1

    i += 1

# Step 2: Reverse each row in place.
i = 0

while i < N:
    left = 0
    right = N - 1

    while left < right:
        matrix[i][left], matrix[i][right] = matrix[i][right], matrix[i][left]
        left += 1
        right -= 1

    i += 1

# Display the rotated matrix.
for row in matrix:
    print(row)v