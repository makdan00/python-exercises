class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def transfer(self, amount, category_instance):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category_instance.name}")
            category_instance.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = self.name.center(30, "*") + "\n"

        items = ""
        for item in self.ledger:
            desc = item["description"][:23]
            amt = f"{item['amount']:.2f}"[:7]
            items += f"{desc:<23}{amt:>7}\n"
        
        total = f"Total: {self.get_balance():.2f}"
        
        return title + items + total


def create_spend_chart(categories):
    chart = "Percentage spent by category\n"
    spendings = []
    for cat in categories:
        withdrawal_amount = sum(-item["amount"] for item in cat.ledger if item["amount"] < 0)
        spendings.append(withdrawal_amount)

    total_spent = sum(spendings)

    percentages = []
    for s in spendings:
        if total_spent > 0:
            pct = int((s / total_spent) * 100 // 10) * 10
        else:
            pct = 0
        percentages.append(pct)
    
    for i in range(100, -1, -10):
        chart += f"{i:>3}|"
        for pct in percentages:
            if pct >= i:
                chart += " o "
            else:
                chart += "   "
        chart += " \n"
        
    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    
    max_len = max(len(cat.name) for cat in categories)
    names = [f"{cat.name:<{max_len}}" for cat in categories]
    
    for i in range(max_len):
        chart += "    "
        for name in names:
            chart += f" {name[i]} "
        chart += " "
        if i < max_len - 1:
            chart += "\n"
    print(chart)
    return chart

food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
create_spend_chart([food,clothing])