def subsets(items):

    if len(items) == 0:
        return [[]]

    first = items[0]

    remaining = items[1:]

    smaller_subsets = subsets(remaining)

    result = []

    # Skip the first item
    for subset in smaller_subsets:

        result.append(subset.copy())

    # Take the first item
    for subset in smaller_subsets:

        new_subset = [first] + subset

        result.append(new_subset)

    return result


def permutations(items):

    if len(items) == 0:
        return [[]]

    result = []

    for i in range(len(items)):

        first = items[i]

        remaining = items[:i] + items[i + 1:]

        smaller_permutations = permutations(remaining)

        for permutation in smaller_permutations:

            new_permutation = [first] + permutation

            result.append(new_permutation)

    return result


# Basic tests
print("Subsets:")
print(subsets([1, 2, 3]))

print("\nPermutations:")
print(permutations([1, 2, 3]))


# Edge cases
print("\nEmpty subsets:")
print(subsets([]))

print("\nEmpty permutations:")
print(permutations([]))


# Tests for n = 0 to 8
print("\nResult Counts:")

for n in range(9):

    items = []

    for i in range(1, n + 1):
        items.append(i)

    all_subsets = subsets(items)

    all_permutations = permutations(items)

    print("n =", n)
    print("Number of subsets:", len(all_subsets))
    print("Number of permutations:", len(all_permutations))
    print()


# Bonus: Subsets whose sum equals target
def subsets_with_sum(items, target):

    if len(items) == 0:

        if target == 0:
            return [[]]

        return []

    first = items[0]

    remaining = items[1:]

    # Skip the first item
    skip = subsets_with_sum(remaining, target)

    # Take the first item
    take = subsets_with_sum(remaining, target - first)

    result = []

    for subset in skip:
        result.append(subset.copy())

    for subset in take:
        result.append([first] + subset)

    return result


print("\nSubsets with target sum:")
print(subsets_with_sum([1, 2, 3, 4, 5], 5))