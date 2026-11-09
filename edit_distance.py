# Time: Exponential, O(3^(m+n)) as a loose upper bound.
# Space: O(m+n) recursion depth.
# Each recursive step explores insertion, deletion and replacement.

def edit_naive(a, b, counter=None):

    if counter is None:
        counter = [0]

    counter[0] += 1

    if len(a) == 0:
        return len(b)

    if len(b) == 0:
        return len(a)

    if a[-1] == b[-1]:
        return edit_naive(a[:-1], b[:-1], counter)

    insert_cost = edit_naive(a, b[:-1], counter)
    delete_cost = edit_naive(a[:-1], b, counter)
    replace_cost = edit_naive(a[:-1], b[:-1], counter)

    smallest = insert_cost

    if delete_cost < smallest:
        smallest = delete_cost

    if replace_cost < smallest:
        smallest = replace_cost

    return 1 + smallest


# Time: O(m*n).
# Space: O(m*n) for the cache, plus recursion depth.
# Each distinct pair of remaining strings is calculated once.

def edit_memo(a, b):

    @lru_cache(None)
    def solve(x, y):

        if len(x) == 0:
            return len(y)

        if len(y) == 0:
            return len(x)

        if x[-1] == y[-1]:
            return solve(x[:-1], y[:-1])

        insert_cost = solve(x, y[:-1])
        delete_cost = solve(x[:-1], y)
        replace_cost = solve(x[:-1], y[:-1])

        smallest = insert_cost

        if delete_cost < smallest:
            smallest = delete_cost

        if replace_cost < smallest:
            smallest = replace_cost

        return 1 + smallest

    result = solve(a, b)

    edit_memo.last_calls = solve.calls
    edit_memo.last_hits = solve.hits
    edit_memo.last_misses = solve.misses

    return result


edit_memo.last_calls = 0
edit_memo.last_hits = 0
edit_memo.last_misses = 0


# Time: O(m*n).
# Space: O(m*n).
# Every table cell uses the previous row, current row's left cell,
# and previous row's diagonal cell.

def edit_table(a, b):

    rows = len(a) + 1
    cols = len(b) + 1

    table = []

    for i in range(rows):
        row = []

        for j in range(cols):
            row.append(0)

        table.append(row)

    # Empty-string base cases.
    for i in range(rows):
        table[i][0] = i

    for j in range(cols):
        table[0][j] = j

    for i in range(1, rows):
        for j in range(1, cols):

            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1]

            else:
                insert_cost = table[i][j - 1]
                delete_cost = table[i - 1][j]
                replace_cost = table[i - 1][j - 1]

                smallest = insert_cost

                if delete_cost < smallest:
                    smallest = delete_cost

                if replace_cost < smallest:
                    smallest = replace_cost

                table[i][j] = 1 + smallest

    return table[rows - 1][cols - 1]


# Hard Bonus: Edit distance using only two rows.
# Time: O(m*n).
# Space: O(min(m, n)).

def edit_table_two_rows(a, b):

    if len(b) > len(a):
        a, b = b, a

    previous = []

    for j in range(len(b) + 1):
        previous.append(j)

    for i in range(1, len(a) + 1):

        current = [i]

        for j in range(1, len(b) + 1):

            if a[i - 1] == b[j - 1]:
                current.append(previous[j - 1])

            else:
                insert_cost = current[j - 1]
                delete_cost = previous[j]
                replace_cost = previous[j - 1]

                smallest = insert_cost

                if delete_cost < smallest:
                    smallest = delete_cost

                if replace_cost < smallest:
                    smallest = replace_cost

                current.append(1 + smallest)

        previous = current

    return previous[len(b)]

# edit_distance("kitten", "sitting")  # 3
# edit_distance("", "abc")            # 3
# edit_distance("same", "same")       # 0
# edit_distance("flaw", "lawn")       # 2
