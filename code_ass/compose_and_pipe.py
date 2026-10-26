
def compose(f, g):
    def combined(x):
        return f(g(x))

    return combined


def pipe(*funcs):
    def pipeline(x):
        result = x

        for func in funcs:
            result = func(result)

        return result

    return pipeline


def strip(text):
    return text.strip()


def lower(text):
    return text.lower()


def remove_vowels(text):
    result = ""

    for ch in text:
        if ch not in "aeiou":
            result += ch

    return result


def reverse(text):
    result = ""

    for i in range(len(text) - 1, -1, -1):
        result += text[i]

    return result


# Test compose
add_one = lambda x: x + 1
double = lambda x: x * 2

print(compose(add_one, double)(5))  # 11
print(pipe(add_one, double)(5))    # 12


# Test text pipeline
pipeline = pipe(strip, lower, remove_vowels, reverse)

print(pipeline("  Hello World  "))
