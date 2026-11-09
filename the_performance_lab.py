# PART 1: RECURSION — COIN CHANGE

# Time Complexity: O(2^amount) upper bound.
# Space Complexity: O(amount) for the recursion stack.

def count_ways_naive(amount, coins):

    def helper(amount, index):

        if amount == 0:
            return 1

        if amount < 0:
            return 0

        if index == len(coins):
            return 0

        # Do not use the current coin
        skip = helper(amount, index + 1)

        # Use the current coin
        take = helper(amount - coins[index], index)

        return take + skip

    return helper(amount, 0)


# PART 2: DECORATOR — MEMOIZATION

def memoize(max_size=None):

    def decorator(func):

        cache = {}

        hits = 0
        misses = 0

        def wrapper(*args):

            nonlocal hits, misses

            key = args

            if key in cache:

                hits += 1

                wrapper.hits = hits
                wrapper.calls = hits + misses

                return cache[key]

            misses += 1

            wrapper.misses = misses
            wrapper.calls = hits + misses

            result = func(*args)

            # Cache only if caching is enabled
            if max_size is None or max_size > 0:

                # Remove oldest entry if cache is full
                if max_size is not None and len(cache) >= max_size:

                    oldest_key = next(iter(cache))

                    del cache[oldest_key]

                cache[key] = result

            return result

        # Expose statistics
        wrapper.hits = 0
        wrapper.misses = 0
        wrapper.calls = 0

        # Expose cache for testing
        wrapper.cache = cache

        return wrapper

    return decorator


# Memoized Coin Change

@memoize()
def count_ways_cached(amount, coins, index):

    if amount == 0:
        return 1

    if amount < 0:
        return 0

    if index == len(coins):
        return 0

    skip = count_ways_cached(amount, coins, index + 1)

    take = count_ways_cached(
        amount - coins[index],
        coins,
        index
    )

    return take + skip


def count_ways_memo(amount, coins):

    # Lists are unhashable, so convert coins to a tuple.
    coins = tuple(coins)

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin values must be positive.")

    return count_ways_cached(amount, coins, 0)


# PART 3: HASH MAPS


# Time Complexity: O(n) average.
# Space Complexity: O(n).


def longest_consecutive(nums):

    numbers = {}

    # Store numbers in a dictionary
    for num in nums:

        numbers[num] = True

    longest = 0

    for num in numbers:

        # Only start counting if predecessor is absent
        if num - 1 not in numbers:

            current = num
            count = 1

            while current + 1 in numbers:

                current += 1

                count += 1

            if count > longest:
                longest = count

    return longest



# Time Complexity: O(n) average.
# Space Complexity: O(n).


def count_pairs(nums, target):

    frequency = {}

    pairs = 0

    for num in nums:

        complement = target - num

        # Count previously encountered complements
        pairs += frequency.get(complement, 0)

        # Update frequency of current number
        if num in frequency:

            frequency[num] += 1

        else:

            frequency[num] = 1

    return pairs


# PART 4: INSTRUMENTATION AND BIG O REPORT


# Naive Fibonacci with a call counter

# Time Complexity: O(2^n).
# Space Complexity: O(n).


def make_naive_fib():

    calls = 0

    def fib(n):

        nonlocal calls

        calls += 1

        fib.calls = calls

        if n <= 1:
            return n

        return fib(n - 1) + fib(n - 2)

    fib.calls = 0

    return fib


fib_naive = make_naive_fib()


# Memoized Fibonacci

# Time Complexity: O(n).
# Space Complexity: O(n).


@memoize()
def fib_memo(n):

    if n <= 1:
        return n

    return fib_memo(n - 1) + fib_memo(n - 2)

# Helper for creating independent Fibonacci functions
def make_fib_function():

    def fib(n):

        if n <= 1:
            return n

        return fib(n - 1) + fib(n - 2)

    return fib


# Compare Fibonacci calls

print("\n========== FIBONACCI COMPARISON ==========")

for n in [10, 20, 25]:

    fib_naive.calls = 0

    naive_result = fib_naive(n)

    naive_calls = fib_naive.calls

    memoized_fib = memoize()(make_fib_function())

    memo_result = memoized_fib(n)

    print("\nn =", n)

    print("Naive result:", naive_result)
    print("Naive calls:", naive_calls)

    print("Memoized result:", memo_result)
    print("Memoized calls:", memoized_fib.calls)


print("\n========== LARGE FIBONACCI NUMBERS ==========")

print("Fib(35):", fib_memo(35))
print("Fib(35) misses:", fib_memo.misses)

print("Fib(90):", fib_memo(90))
print("Fib(90) misses:", fib_memo.misses)


# PART 4B: MEMOIZED COIN CHANGE STATISTICS


print("\n========== COIN CHANGE ==========")

coin_result = count_ways_memo(100, [1, 5, 10, 25, 50])

print("Result:", coin_result)
print("Cache hits:", count_ways_cached.hits)
print("Cache misses:", count_ways_cached.misses)
print("Total calls:", count_ways_cached.calls)


# Naive version for 100 is intentionally not executed here
# because its exponential runtime can be extremely large.
# Try a smaller input to observe its behavior:

print("\nNaive coin change test:")
print("Result:", count_ways_naive(10, [1, 5, 10, 25, 50]))



# PART 4C: TEST CACHE SIZE AND EVICTION


@memoize(max_size=3)
def square(number):

    return number * number


print("\n========== CACHE SIZE TEST ==========")

for number in [1, 2, 3, 4, 5]:

    print("Input:", number)
    print("Result:", square(number))
    print("Cache:", square.cache)
    print("Cache size:", len(square.cache))


# Request an evicted value
print("\nRequesting an evicted value:")

print("Result:", square(1))

print("Cache:", square.cache)
print("Cache size:", len(square.cache))

print("Hits:", square.hits)
print("Misses:", square.misses)
print("Calls:", square.calls)


# PART 4D: TEST HASH MAP FUNCTIONS


print("\n========== LONGEST CONSECUTIVE ==========")

print(longest_consecutive([100, 4, 200, 1, 3, 2]))
print(longest_consecutive([]))
print(longest_consecutive([5, 5, 5]))
print(longest_consecutive([0, -1, 1, 2, -2]))


print("\n========== COUNT PAIRS ==========")

print(count_pairs([1, 5, 7, -1, 5], 6))
print(count_pairs([1, 1, 1], 2))
print(count_pairs([], 5))


# PART 4E: BIG O COMPLEXITY REPORT


print("\n========== BIG O REPORT ==========")

headers = [
    "Function Name",
    "Time Complexity",
    "Space Complexity"
]

rows = [

    ["count_ways_naive", "O(2^amount)", "O(amount)"],

    ["count_ways_cached", "O(amount * k)", "O(amount * k)"],

    ["count_ways_memo", "O(amount * k)", "O(amount * k)"],

    ["memoize", "O(1) average per lookup",
     "O(cache size)"],

    ["longest_consecutive", "O(n) average", "O(n)"],

    ["count_pairs", "O(n) average", "O(n)"],

    ["fib_naive", "O(2^n)", "O(n)"],

    ["fib_memo", "O(n)", "O(n)"]

]

widths = [25, 25, 25]

print(
    headers[0].ljust(widths[0]),
    headers[1].ljust(widths[1]),
    headers[2].ljust(widths[2])
)

print("-" * sum(widths))

for row in rows:

    print(
        row[0].ljust(widths[0]),
        row[1].ljust(widths[1]),
        row[2].ljust(widths[2])
    )


# PART 5: WRITTEN ANALYSIS


# 1. Naive Fibonacci has O(2^n) time complexity because
#    it repeatedly recalculates the same Fibonacci values.
#    Memoized Fibonacci has O(n) time complexity because
#    previously calculated results are stored and reused.


# 2. Memoizing longest_consecutive gives almost no benefit
#    because the function processes a new input list in one
#    linear pass and does not repeatedly solve the same
#    subproblems.


# 3. Dictionary lookup takes O(1) average time because a
#    hash function calculates where a key should be stored.
#    Collisions can make lookup slower, potentially O(n)
#    in the worst case.


# 4. Memoization is a bad idea for functions with side effects,
#    such as functions that send emails or make payments.
#    Returning a cached result could skip the required action.


# 5. memoize(max_size=3) has O(1) bounded cache space,
#    excluding the function's own execution memory.
#    A very small cache causes frequent evictions and
#    repeated calculations, reducing the benefit of caching.
