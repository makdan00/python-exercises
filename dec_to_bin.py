num = int(input("Enter a nuber: "))

if num < 0:
    raise ValueError("Number must be positive")

if num == 0:
    binary = "0"
else:
    binary = ""

    while num > 0:
        remainder = num % 2
        binary = str(remainder) + binary
        num //= 2

print(f"Binary: {binary}")