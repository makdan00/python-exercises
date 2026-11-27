
# SIMPLE ATM SSTEM

balance = 1000.00
pin = "1234"
transaction_history = []
max_attempts = 3

# Login
attempts = 0

while attempts < max_attempts:
    entered_pin = input("Enter your 4-digit PIN: ")

    if entered_pin == pin:
        print("\nLogin Successful!")
        break
    else:
        attempts += 1
        print(f"Incorrect PIN. Attempts left: {max_attempts - attempts}")

if attempts == max_attempts:
    print("\nYour account has been blocked.")
    exit()

# ATM menu
while True:

    print("\n========== ATM MENU ==========")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Fast Cash")
    print("5. Change PIN")
    print("6. Transaction History")
    print("7. Exit")

    choice = input("Choose an option: ")

    # Check balance
    if choice == "1":
        print(f"\nCurrent Balance: ${balance:.2f}")

    # Deposit
    elif choice == "2":
        try:
            amount = float(input("Enter amount to deposit: $"))

            if amount <= 0:
                print("Invalid amount.")
            else:
                balance += amount
                transaction_history.append(f"Deposited ${amount:.2f}")
                print("Deposit Successful.")
                print(f"New Balance: ${balance:.2f}")

        except ValueError:
            print("Please enter a valid number.")

    # Withdraw
    elif choice == "3":
        try:
            amount = float(input("Enter amount to withdraw: $"))

            if amount <= 0:
                print("Invalid amount.")

            elif amount > balance:
                print("Insufficient Balance.")

            else:
                balance -= amount
                transaction_history.append(f"Withdrew ${amount:.2f}")
                print("Withdrawal Successful.")
                print(f"Remaining Balance: ${balance:.2f}")

        except ValueError:
            print("Invalid input.")

    # Fasr cash
    elif choice == "4":

        print("\nFast Cash")
        print("1. $500")
        print("2. $1000")
        print("3. $2000")
        print("4. $5000")

        option = input("Select: ")

        if option == "1":
            amount = 500
        elif option == "2":
            amount = 1000
        elif option == "3":
            amount = 2000
        elif option == "4":
            amount = 5000
        else:
            print("Invalid selection.")
            continue

        if amount > balance:
            print("Insufficient Balance.")
        else:
            balance -= amount
            transaction_history.append(f"Fast Cash Withdrawal ${amount:.2f}")
            print("Please take your cash.")
            print(f"Remaining Balance: ${balance:.2f}")

    # Change pin
    elif choice == "5":
        old_pin = input("Enter current PIN: ")

        if old_pin == pin:
            new_pin = input("Enter new PIN: ")
            confirm_pin = input("Confirm new PIN: ")

            if new_pin == confirm_pin:
                pin = new_pin
                print("PIN changed successfully.")
            else:
                print("PINs do not match.")
        else:
            print("Incorrect current PIN.")

    # Transaction history
    elif choice == "6":

        if len(transaction_history) == 0:
            print("No transactions yet.")
        else:
            print("\nTransaction History")
            print("----------------------")

            for transaction in transaction_history:
                print(transaction)

    # Exit
    elif choice == "7":
        print("\nThank you for banking with us.")
        print(f"Final Balance: ${balance:.2f}")
        break

    else:
        print("Invalid option. Please try again.")

