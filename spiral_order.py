def spiral_order(matrix):
    if len(matrix) == 0:
        return []

    result = []

    top = 0
    bottom = len(matrix) - 1
    left = 0
    right = len(matrix[0]) - 1

    while top <= bottom and left <= right:

        # Traverse the top row.
        for col in range(left, right + 1):
            result.append(matrix[top][col])

        top += 1

        # Traverse the right column.
        for row in range(top, bottom + 1):
            result.append(matrix[row][right])

        right -= 1

        # Traverse the bottom row.
        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])

            bottom -= 1

        # Traverse the left column.
        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])

            left += 1

    return result


# Bonus: Build an n by n matrix in spiral order.

def spiral_fill(n):
    if n < 0:
        raise ValueError("Size must be non-negative")

    matrix = []

    for row in range(n):
        new_row = []

        for col in range(n):
            new_row.append(0)

        matrix.append(new_row)

    top = 0
    bottom = n - 1
    left = 0
    right = n - 1

    number = 1

    while top <= bottom and left <= right:

        for col in range(left, right + 1):
            matrix[top][col] = number
            number += 1

        top += 1

        for row in range(top, bottom + 1):
            matrix[row][right] = number
            number += 1

        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                matrix[bottom][col] = number
                number += 1

            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                matrix[row][left] = number
                number += 1

            left += 1

    return matrix
