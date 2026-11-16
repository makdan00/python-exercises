# num_1 = int(input("Enter first number: "))
# num_2 = int(input("Enter second number: "))
# op = input("Enter an operator: ")
# if op == "+":
#     print(num_1 + num_2)
# elif op == "-":
#     print(num_1 - num_2)
# elif op == "*":
#     print(num_1 * num_2)
# elif op == "/":
#     if num_2 == 0:
#         print("Cannot divide by zero.")
#     else:
#         print(num_1 / num_2)
# else:
#     print("Invalid operator")


def run_calculator():
    total = 0.0
    history = []

    print("Continuous Calculator Started (Initial Total: 0.0)")
    print("Commands: '<operator> <number>' (e.g., + 5, * 2.5), 'undo', or 'exit'")

    while True:
        user_input = input("\nInput: ").strip().lower()

        if user_input == "exit":
            print("Exiting calculator.")
            break

        if user_input == "undo":
            if history:
                total = history.pop()
                print(f"Result: {total:g}")
            else:
                print("Nothing to undo.")
                print(f"Result: {total:g}")
            continue

        parts = user_input.split()
        if len(parts) != 2:
            print("Invalid format. Use '<operator> <number>' (e.g., + 5).")
            continue

        operator, num_str = parts

        try:
            num = float(num_str)
        except ValueError:
            print("Invalid number. Please enter a valid integer or decimal.")
            continue

        if operator == "+":
            history.append(total)
            total += num
        elif operator == "-":
            history.append(total)
            total -= num
        elif operator == "*":
            history.append(total)
            total *= num
        elif operator == "/":
            if num == 0:
                print("Error: Cannot divide by zero.")
                continue
            history.append(total)
            total /= num
        else:
            print(f"Invalid operator '{operator}'. Use +, -, *, or /.")
            continue

        print(f"Result: {total:g}")


if __name__ == "__main__":
    run_calculator()


