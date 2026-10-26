
def flatten(nested):
    if not isinstance(nested, list):
        return [nested]

    if len(nested) == 0:
        return []

    return flatten(nested[0]) + flatten(nested[1:])


def group_by(items, key_fn):
    groups = {}

    for item in items:
        key = key_fn(item)

        if key not in groups:
            groups[key] = []

        groups[key].append(item)

    return groups


def combined(nested):
    words = flatten(nested)
    return group_by(words, lambda w: w[0])


# Test flatten
print(flatten([1, [2, [3, [4]], 5]]))

# Test group_by
print(group_by(
    ["apple", "avocado", "banana"],
    lambda w: w[0]
))

# Test combined
print(combined([
    ["apple", "avocado"],
    ["banana"],
    [["cherry"]]
]))
