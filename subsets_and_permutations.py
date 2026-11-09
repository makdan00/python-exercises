def subsets(items):
    if len(items) == 0:
        return [[]]

    result = []

    for i in range(len(items)):

        first = items[i]

        remaining = items[i + 1:]

        smaller_subsets = subsets(remaining)

        for subset in smaller_subsets:

            result.append([first] + subset)

    result.append([])

    return result

def permutations(items):

    # Base case
    if len(items) == 0:
        return [[]]

    result = []

    # Try every item as the first element
    for i in range(len(items)):

        first = items[i]

        # Create a new list without the selected element
        remaining = items[:i] + items[i + 1:]

        # Recursively permute the remaining elements
        smaller_permutations = permutations(remaining)

        # Attach the selected element to each permutation
        for perm in smaller_permutations:

            result.append([first] + perm)

    return result

