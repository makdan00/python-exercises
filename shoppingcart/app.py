import tkinter as tk
from tkinter import messagebox


# ---------- LOGIC (no tkinter, print, or input) ----------
def add_item(cart, name, price, qty):
    for item in cart:
        if item["name"].lower() == name.lower():
            item["qty"] += qty
            return
    cart.append({"name": name, "price": price, "qty": qty})


def remove_item(cart, name):
    for i, item in enumerate(cart):
        if item["name"].lower() == name.lower():
            cart.pop(i)
            return True
    return False


def cart_total(cart):
    return sum(item["price"] * item["qty"] for item in cart)


def apply_discount(total, percent):
    return total - (total * (percent / 100))


def clear_cart(cart):
    cart.clear()


cart = []


# ---------- WINDOW CODE ----------
def update_display(discount_percent=0.0):
    cart_listbox.delete(0, tk.END)
    for item in cart:
        subtotal = item["price"] * item["qty"]
        line = (
            f"{item['name']} — ${item['price']:.2f} x {item['qty']} ="
            f" ${subtotal:.2f}"
        )
        cart_listbox.insert(tk.END, line)

    total = cart_total(cart)
    if discount_percent > 0:
        final_total = apply_discount(total, discount_percent)
        total_label.config(
            text=(
                f"Subtotal: ${total:.2f} | After {discount_percent}% off:"
                f" ${final_total:.2f}"
            )
        )
    else:
        total_label.config(text=f"Total: ${total:.2f}")


def on_add():
    name = entry_name.get().strip()
    if not name:
        messagebox.showerror("Invalid Input", "Please enter an item name.")
        return

    try:
        price = float(entry_price.get())
        qty = int(entry_qty.get())
    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Price must be a decimal/number and Quantity must be a whole"
            " number.",
        )
        return

    if price < 0 or qty <= 0:
        messagebox.showerror(
            "Invalid Input", "Price cannot be negative and Quantity must be at"
            " least 1."
        )
        return

    add_item(cart, name, price, qty)
    entry_name.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_qty.delete(0, tk.END)
    update_display()


def on_remove():
    name = entry_name.get().strip()
    if not name:
        messagebox.showerror(
            "Invalid Input", "Enter the name of the item to remove."
        )
        return

    removed = remove_item(cart, name)
    if not removed:
        messagebox.showerror("Not Found", f"'{name}' is not in the cart.")
        return

    entry_name.delete(0, tk.END)
    update_display()


def on_discount():
    try:
        percent = float(entry_discount.get())
    except ValueError:
        messagebox.showerror(
            "Invalid Input", "Please enter a valid number for the discount %."
        )
        return

    if not (0 <= percent <= 100):
        messagebox.showerror(
            "Invalid Input", "Discount must be between 0 and 100."
        )
        return

    update_display(discount_percent=percent)


def on_clear():
    clear_cart(cart)
    entry_name.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_qty.delete(0, tk.END)
    entry_discount.delete(0, tk.END)
    update_display()


# Window Setup
root = tk.Tk()
root.title("Shopping Cart Manager")
root.geometry("520x600")
root.resizable(False, False)  # Fixed starting size

tk.Label(root, text="Item Name:").pack(pady=(10, 0))
entry_name = tk.Entry(root, width=30)
entry_name.pack()

tk.Label(root, text="Price ($):").pack(pady=(5, 0))
entry_price = tk.Entry(root, width=30)
entry_price.pack()

tk.Label(root, text="Quantity:").pack(pady=(5, 0))
entry_qty = tk.Entry(root, width=30)
entry_qty.pack()

tk.Label(root, text="Discount (%):").pack(pady=(5, 0))
entry_discount = tk.Entry(root, width=30)
entry_discount.pack()

btn_frame = tk.Frame(root)
btn_frame.pack(pady=12)

tk.Button(btn_frame, text="Add Item", width=12, command=on_add).grid(
    row=0, column=0, padx=5, pady=3
)
tk.Button(btn_frame, text="Remove Item", width=12, command=on_remove).grid(
    row=0, column=1, padx=5, pady=3
)
tk.Button(btn_frame, text="Apply Discount", width=12, command=on_discount).grid(
    row=1, column=0, padx=5, pady=3
)
tk.Button(btn_frame, text="Clear / Reset", width=12, command=on_clear).grid(
    row=1, column=1, padx=5, pady=3
)

# Display Area (Listbox + Total Label)
tk.Label(root, text="Cart Items:").pack()
cart_listbox = tk.Listbox(root, width=50, height=8)
cart_listbox.pack(pady=5)

total_label = tk.Label(
    root, text="Total: $0.00", font=("Arial", 11, "bold")
)
total_label.pack(pady=10)

footer_label = tk.Label(
    root,
    text="Built by Daniel Makinde",
    font=("Arial", 11, "italic")
)
footer_label.pack(side=tk.BOTTOM, pady=10)

root.mainloop()
