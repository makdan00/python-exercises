def hanoi(n, source, target, helper):

    if n <= 0:
        return []

    if n == 1:
        return [(source, target)]

    moves = []

    moves += hanoi(n - 1, source, helper, target)

    moves.append((source, target))

    moves += hanoi(n - 1, helper, target, source)

    return moves


# Tests
print(hanoi(1, "A", "C", "B"))

print(hanoi(3, "A", "C", "B"))


# Number of moves for n = 1 to 10
for n in range(1, 11):

    moves = hanoi(n, "A", "C", "B")

    print("Disks:", n, "Moves:", len(moves))


# Bonus: Verify the mathematical pattern
for n in range(1, 13):

    moves = hanoi(n, "A", "C", "B")
    expected = 2 ** n - 1

    print(
        "n =", n,
        "Actual:", len(moves),
        "Expected:", expected,
        "Match:", len(moves) == expected
    )