# MAIN TEST SECTION

if __name__ == "__main__":

    # C1
    print("\nC1 — BALANCED BRACKETS")

    print(is_balanced("(a + b) * [c - d]"))
    print(is_balanced("{[()]}"))
    print(is_balanced("([)]"))
    print(is_balanced("(("))
    print(is_balanced("}{"))
    print(is_balanced(""))
    print("Maximum depth:", max_depth("((a)(b))"))

    # C2
    print("\nC2 — INSERTION SORT")

    test_lists = [
        [5, 2, 4, 1],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        []
    ]

    for numbers in test_lists:
        data = numbers[:]
        counts = insertion_sort(data)
        print(data, counts)

    for size in [10, 20]:

        sorted_list = []

        for number in range(size):
            sorted_list.append(number)

        reversed_list = []

        for number in range(size, 0, -1):
            reversed_list.append(number)

        sorted_counts = insertion_sort(sorted_list)
        reversed_counts = insertion_sort(reversed_list)

        print("Size:", size)
        print("Sorted:", sorted_counts)
        print("Reversed:", reversed_counts)

    print(
        "Pattern: Already sorted lists require fewer comparisons "
        "and no shifts, while reversed lists require the most work."
    )

    # C3
    print("\nC3 — RECURSION TOOLKIT")

    print(digit_sum(1234))
    print(digit_sum(0))
    print(reverse_text("abc"))
    print(reverse_text(""))
    print(count_char("banana", "a"))
    print(power(2, 10))
    print(power(5, 0))
    print(power_fast(2, 1000))

    # C4
    print("\nC4 — SPIRAL ORDER")

    matrix1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    matrix2 = [
        [1, 2, 3, 4],
        [5, 6, 7, 8]
    ]

    print(spiral_order(matrix1))
    print(spiral_order(matrix2))
    print(spiral_order([[1], [2], [3]]))
    print(spiral_order([]))
    print(spiral_fill(3))

    # C5
    print("\nC5 — SHOP INVENTORY")

    stock = {
        "rice": 10,
        "beans": 5
    }

    print("Original:", stock)

    new_stock = restock(stock, "gari", 8)
    print("After restocking:", new_stock)
    print("Original remains:", stock)

    sold_stock, success = sell(stock, "rice", 4)
    print("After selling:", sold_stock, success)
    print("Original remains:", stock)

    failed_stock, success = sell(stock, "beans", 9)
    print("Failed sale:", failed_stock, success)
    print("Original remains:", stock)

    exact_stock, success = sell(stock, "rice", 10)
    print("Exact sale:", exact_stock, success)

    print("Low stock:", low_stock(stock, 6))
    print("Total items:", total_items(stock))

    prices = {
        "rice": 1500,
        "beans": 2000
    }

    print("Inventory value:", inventory_value(stock, prices))

    # C6
    print("\nC6 — TIC-TAC-TOE")

    board1 = [
        ["X", "X", "X"],
        ["O", "O", " "],
        [" ", " ", " "]
    ]

    board2 = [
        ["O", "X", "X"],
        ["X", "O", " "],
        [" ", " ", "O"]
    ]

    board3 = [
        ["X", "O", "X"],
        ["O", "X", "O"],
        ["O", "X", "O"]
    ]

    board4 = [
        ["X", " ", " "],
        [" ", "O", " "],
        [" ", " ", " "]
    ]

    empty_board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    print(game_status(board1))
    print(game_status(board2))
    print(game_status(board3))
    print(game_status(board4))
    print(game_status(empty_board))

    # E1
    print("\nE1 — DYNAMIC PROGRAMMING")

    print(count_ways_dp(5, [1, 2, 5]))
    print(count_ways_dp(100, [1, 5, 10, 25, 50]))
    print(count_ways_dp(0, [1, 2]))
    print(count_ways_dp(10000, [1, 5, 10, 25, 50]))

    print(min_coins(11, [1, 2, 5]))
    print(min_coins(100, [1, 5, 10, 25, 50]))
    print(min_coins(3, [2]))
    print(min_coins(0, [1]))
    print(min_coins_with_list(11, [1, 2, 5]))

    # The recursive version repeatedly recalculates the same
    # subproblems and its recursion depth grows with the amount.
    # The bottom-up version calculates each table entry once.

    # E2
    print("\nE2 — CACHE")

    sequence = [1, 2, 1, 3, 2, 1]

    for number in sequence:
        lru_square(number)

    print("LRU hits:", lru_square.hits)
    print("LRU misses:", lru_square.misses)
    print("LRU calls:", lru_square.calls)
    print("LRU keys:", lru_square.keys())

    for number in sequence:
        fifo_square(number)

    print("FIFO hits:", fifo_square.hits)
    print("FIFO misses:", fifo_square.misses)
    print("FIFO calls:", fifo_square.calls)
    print("FIFO keys:", fifo_square.keys())

    # FIFO performed better on this particular sequence.
    # FIFO favours workloads where old entries are unlikely
    # to be requested again. LRU favours workloads where
    # recently used entries are likely to be used again.
    #
    # LRU cache hits use O(1) average dictionary operations.
    # Removing and reinserting a key also takes O(1) average time.
    #
    # A web browser can use LRU to retain recently accessed pages.

    # E3
    print("\nE3 — SHORTEST ROUTE")

    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D", "E"],
        "D": ["F"],
        "E": ["F"],
        "F": []
    }

    print(shortest_path(graph, "A", "F"))
    print(shortest_path(graph, "A", "A"))
    print(shortest_path(graph, "F", "A"))
    print(reachable(graph, "A"))
    print(reachable(graph, "C"))
    print(has_cycle(graph))

    cyclic_graph = {
        "X": ["Y"],
        "Y": ["X"]
    }

    print(has_cycle(cyclic_graph))

    # E4
    print("\nE4 — EDIT DISTANCE")

    pairs = [
        ("kitten", "sitting"),
        ("flaw", "lawn"),
        ("intention", "execution")
    ]

    for a, b in pairs:

        naive_counter = [0]

        naive_result = edit_naive(a, b, naive_counter)
        memo_result = edit_memo(a, b)
        table_result = edit_table(a, b)
        two_row_result = edit_table_two_rows(a, b)

        print("\nStrings:", a, b)
        print("Naive:", naive_result)
        print("Naive calls:", naive_counter[0])
        print("Memoized:", memo_result)
        print("Memoized calls:", edit_memo.last_calls)
        print("Memoized hits:", edit_memo.last_hits)
        print("Table:", table_result)
        print("Two rows:", two_row_result)

        assert naive_result == memo_result
        assert memo_result == table_result
        assert table_result == two_row_result

    # Comparison table using string formatting.

    print("\nFUNCTION | RESULT | CALLS/TABLE CELLS | TIME | SPACE")

    a = "flaw"
    b = "lawn"

    counter = [0]

    naive_result = edit_naive(a, b, counter)
    memo_result = edit_memo(a, b)
    table_result = edit_table(a, b)

    print(
        "Naive |", naive_result,
        "|", counter[0],
        "| Exponential | O(m+n)"
    )

    print(
        "Memo |", memo_result,
        "|", edit_memo.last_calls,
        "| O(m*n) | O(m*n)"
    )

    print(
        "Table |", table_result,
        "|", (len(a) + 1) * (len(b) + 1),
        "| O(m*n) | O(m*n)"
    )

    # Naive recursion has exponential time complexity because
    # it repeatedly solves overlapping subproblems.
    #
    # Memoization and bottom-up dynamic programming take O(m*n)
    # time and O(m*n) space.
    #
    # For strings of length 5000, the two-row bottom-up approach
    # is preferable because it avoids deep recursion and uses
    # O(min(m,n)) auxiliary space.
    #
    # Each full-table cell needs the previous row, the current
    # row's left cell and the previous row's diagonal cell.
    # Therefore, only two rows are necessary.

    # Verify the two-row solution on five pairs.

    verification_pairs = [
        ("kitten", "sitting"),
        ("flaw", "lawn"),
        ("", "abc"),
        ("same", "same"),
        ("book", "back")
    ]

    for a, b in verification_pairs:
        assert edit_table(a, b) == edit_table_two_rows(a, b)

    print("\nAll edit-distance verification tests passed.")

    # F
    print("\nF — YOUR OWN ADVENTURE")

    play_game()