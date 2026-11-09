# Time: O(amount * number_of_coins).
# Space: O(amount).
# Each table entry stores the combinations using the coins
# processed so far.

def count_ways_dp(amount, coins):
    if amount < 0:
        return 0

    table = [0] * (amount + 1)
    table[0] = 1

    for coin in coins:
        if coin <= 0:
            raise ValueError("Coin denominations must be positive")

        for current in range(coin, amount + 1):
            table[current] += table[current - coin]

    return table[amount]


# Time: O(amount * number_of_coins).
# Space: O(amount).
# Each amount uses the best previously calculated smaller amount.

def min_coins(amount, coins):
    if amount < 0:
        return -1

    table = [float("inf")] * (amount + 1)
    table[0] = 0

    for current in range(1, amount + 1):
        for coin in coins:
            if coin <= 0:
                raise ValueError("Coin denominations must be positive")

            if coin <= current:
                candidate = table[current - coin] + 1

                if candidate < table[current]:
                    table[current] = candidate

    if table[amount] == float("inf"):
        return -1

    return table[amount]


# Bonus: Return the minimum number of coins and the coins used.

def min_coins_with_list(amount, coins):
    if amount < 0:
        return -1, []

    table = [float("inf")] * (amount + 1)
    previous_coin = [None] * (amount + 1)

    table[0] = 0

    for current in range(1, amount + 1):
        for coin in coins:
            if coin <= 0:
                raise ValueError("Coin denominations must be positive")

            if coin <= current:
                candidate = table[current - coin] + 1

                if candidate < table[current]:
                    table[current] = candidate
                    previous_coin[current] = coin

    if table[amount] == float("inf"):
        return -1, []

    used = []
    current = amount

    while current > 0:
        coin = previous_coin[current]
        used.append(coin)
        current -= coin

    return table[amount], used


# Examples
# count_ways_dp(5, [1, 2, 5])             # 4
# count_ways_dp(100, [1, 5, 10, 25, 50])  # 292
# count_ways_dp(0, [1, 2])                # 1
# min_coins(11, [1, 2, 5])                # 3   (5 + 5 + 1)
# min_coins(100, [1, 5, 10, 25, 50])      # 2   (50 + 50)
# min_coins(3, [2])                       # -1
# min_coins(0, [1])                       # 0
