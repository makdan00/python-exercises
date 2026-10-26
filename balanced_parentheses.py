def is_balanced(value):
    stack = []
    matching_brackets = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    for char in value:
        if char in "([{":
            stack.append(char)

        elif char in ")]}":
            if not stack:
                return "Not balanced"

            last_opening = stack.pop()

            if last_opening != matching_brackets[char]:
                return "Not balanced"

    if stack:
        return "Not balanced"

    return "Balanced"


print(is_balanced("(a + b) * [c - d]"))
print(is_balanced("(a + b)]"))
print(is_balanced("((a + b)"))
print(is_balanced("[(a + b) * {c - d}]"))
print(is_balanced("([)]"))