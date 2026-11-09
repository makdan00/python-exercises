def integer_to_roman(number):

    if number < 1 or number > 3999:
        return ""

    roman_values = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I")
    ]

    roman = ""

    for value, symbol in roman_values:

        while number >= value:
            roman += symbol
            number -= value

    return roman


# Roman to Integer (Week 7 inverse function)
def roman_to_integer(roman):

    values = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }

    total = 0
    i = 0

    while i < len(roman):

        current = values[roman[i]]

        if i + 1 < len(roman) and current < values[roman[i + 1]]:
            total -= current

        else:
            total += current

        i += 1

    return total


# Tests
test_numbers = [3, 58, 1994, 3999, 1, 49, 944]

for number in test_numbers:

    roman = integer_to_roman(number)

    print(number, "→", roman)


# Bonus: All round trips
passed = True

for number in range(1, 4000):

    roman = integer_to_roman(number)
    converted = roman_to_integer(roman)

    if converted != number:
        print("First failure:", number)
        passed = False
        break

if passed:
    print("All round trips passed")