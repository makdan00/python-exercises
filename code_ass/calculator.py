num_1 = int(input("Enter first number: "))
num_2 = int(input("Enter second number: "))
op = input("Enter an operator: ")
if op == "+":
    print(num_1 + num_2)
elif op == "-":
    print(num_1 - num_2)
elif op == "*":
    print(num_1 * num_2)
elif op == "/":
    if num_2 == 0:
        print("Cannot divide by zero.")
    else:
        print(num_1 / num_2)
else:
    print("Invalid operator")
