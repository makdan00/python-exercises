matching_brackets = {
        ")": "(",
        "]": "[",
        "}": "{"
    }


def is_balanced(text):
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)

        elif char in ")]}":
            if not stack:
                return False


            if stack.pop() != matching_brackets[char]:
                return False

    return len(stack) == 0


# print(is_balanced("(a + b) * [c - d]"))
# print(is_balanced("(a + b)]"))
# print(is_balanced("((a + b)"))
# print(is_balanced("[(a + b) * {c - d}]"))
# print(is_balanced("([)]"))

def max_depth(text):
    depth = 0
    deepest = 0
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
            depth += 1

            if depth > deepest:
                deepest = depth

        elif char in ")]}":
            if not stack:
                return -1

            if stack.pop() != matching_brackets[char]:
                return -1

            depth -= 1

    if len(stack) != 0:
        return -1

    return deepest


#test
texts = ['("(a + b) * [c - d]")',
         '("{[()]}")',
         '("([)]") ',
         '("((")',
         '("}{")',
         '("")',
         '("((a)(b))")  '
]
for text in texts:
    print(is_balanced(text))
    print(max_depth(text))
    print()





