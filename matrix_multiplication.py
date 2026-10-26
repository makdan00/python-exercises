A = [
    [1, 2],
    [3, 4]
]

B = [
    [5, 6],
    [7, 8]
]

rows_A = len(A)
cols_A = len(A[0])
rows_B = len(B)
cols_B = len(B[0])

if cols_A != rows_B:
    print("Matrix multiplication is not possible.")
else:
    result = []

    i = 0
    while i < rows_A:
        row = []
        j = 0

        while j < cols_B:
            total = 0
            k = 0

            while k < cols_A:
                total += A[i][k] * B[k][j]
                k += 1

            row.append(total)
            j += 1

        result.append(row)
        i += 1

    print("Product Matrix:")

    for row in result:
        print(row)