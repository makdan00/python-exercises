def digit_sum(n):
    if n < 0:
        raise ValueError("Number must be positive")

    if n < 10:
        return n

    return n % 10 + digit_sum(n // 10)

def reverse_text(text):
    if len(text) == 0:
        return ""

    return reverse_text(text[1:]) + text[0]

def count_char(text, ch):
    if len(text) == 0:
        return 0

    if text[0] == ch:
        return 1 + count_char(text[1:], ch)

    return count_char(text[1:], ch)

def power(base, exp):
    if exp < 0:
        raise ValueError("Exponent must be positive")

    if exp == 0:
        return 1

    return base * power(base, exp - 1)


# Bonus: Fast recursive exponentiation.

def power_fast(base, exp):
    if exp < 0:
        raise ValueError("Exponent must be non-negative")

    if exp == 0:
        return 1

    half = power_fast(base, exp // 2)

    if exp % 2 == 0:
        return half * half

    return base * half * half

print(digit_sum(1234))                  # 10
print(digit_sum(0))                     # 0
print(reverse_text("abc"))              # "cba"
print(reverse_text(""))                 # ""
print(count_char("banana", "a"))        # 3
print(power(2, 10))                     # 1024
print(power(5, 0))                      # 1
