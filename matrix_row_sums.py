matrix = [[2, 4, 6], [1, 3, 5], [10, 20, 30]]
num_rows = len(matrix)
num_cols = len(matrix[0])
row_sums = [0] * num_rows
col_sums = [0] * num_cols
    
for r in range(num_rows):
    for c in range(num_cols):
        value = matrix[r][c]
        row_sums[r] += value
        col_sums[c] += value
    row_average = row_sums[r] / num_cols
    print(f"Row {r+1} total: {row_sums[r]} | Row {r+1} average: {row_average}")

for index,num in enumerate(col_sums):
    print(f"Column {index + 1} total: {num}")
