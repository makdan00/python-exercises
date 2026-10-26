N = int(input("Enter the number of terms: "))

a = 0
b = 1
even_sum = 0
sequence = ""

i = 0

while i < N:
    sequence += str(a)

    if i < N - 1:
        sequence += ", "

    if a % 2 == 0:
        even_sum += a

    a, b = b, a + b
    i += 1

print(f"Sequence: {sequence}")
print(f"Even Sum: {even_sum}")

reversed_sequence = ""
i = len(sequence) - 1

a = 0
b = 1
i = 0
reversed_sequence = ""

while i < N:
    a, b = b, a + b
    i += 1

a = 0
b = 1
i = 0

while i < N:
    reversed_sequence = str(a) + (
        ", " + reversed_sequence if reversed_sequence else ""
    )
    a, b = b, a + b
    i += 1

print(f"Reversed: {reversed_sequence}")