
transactions = [
    {"name": "Laptop", "amount": 250000, "type": "expense"},
    {"name": "Salary", "amount": 500000, "type": "income"},
    {"name": "Internet", "amount": 30000, "type": "expense"},
    {"name": "Freelance", "amount": 150000, "type": "income"},
    {"name": "Food", "amount": 45000, "type": "expense"}
]


def get_income(transactions):
    return list(
        filter(lambda transaction: transaction["type"] == "income", transactions)
    )


def get_expenses(transactions):
    return list(
        filter(lambda transaction: transaction["type"] == "expense", transactions)
    )


def calculate_total(transactions):
    amounts = list(map(lambda transaction: transaction["amount"], transactions))

    total = 0

    for amount in amounts:
        total += amount

    return total


def find_largest(expenses):
    if len(expenses) == 0:
        return None

    largest = expenses[0]

    for expense in expenses:
        if expense["amount"] > largest["amount"]:
            largest = expense

    return largest


def get_balance(total_income, total_expenses):
    return total_income - total_expenses


def get_status(balance):
    if balance > 0:
        return "Positive balance"
    elif balance < 0:
        return "Negative balance"
    else:
        return "Break-even"


# Analyze transactions
income = get_income(transactions)
expenses = get_expenses(transactions)

total_income = calculate_total(income)
total_expenses = calculate_total(expenses)
balance = get_balance(total_income, total_expenses)

largest_expense = find_largest(expenses)
expense_count = len(expenses)
status = get_status(balance)


# Output stays outside the analysis functions
print(f"Total income: {total_income}")
print(f"Total expenses: {total_expenses}")
print(f"Balance: {balance}")

if largest_expense is None:
    print("Largest expense: None")
else:
    print(
        f"Largest expense: {largest_expense['name']} "
        f"({largest_expense['amount']})"
    )

print(f"Number of expenses: {expense_count}")
print(f"Status: {status}")
