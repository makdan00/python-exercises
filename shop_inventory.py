def restock(stock, item, qty):
    if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
        return None

    new_stock = {}

    for name in stock:
        new_stock[name] = stock[name]

    if item in new_stock:
        new_stock[item] += qty
    else:
        new_stock[item] = qty

    return new_stock


def sell(stock, item, qty):
    if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
        return stock, False

    if item not in stock:
        return stock, False

    if stock[item] < qty:
        return stock, False

    new_stock = {}

    for name in stock:
        new_stock[name] = stock[name]

    new_stock[item] -= qty

    return new_stock, True


def low_stock(stock, limit):
    result = []

    for item in stock:
        if stock[item] < limit:
            result.append(item)

    return result


def total_items(stock):
    total = 0

    for item in stock:
        total += stock[item]

    return total


# Bonus: Calculate total inventory value.

def inventory_value(stock, prices):
    total = 0

    for item in stock:
        if item in prices:
            total += stock[item] * prices[item]

    return total