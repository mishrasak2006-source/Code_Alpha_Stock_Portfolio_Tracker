# ------------------------------------------
# Project : Stock Portfolio Tracker

# ------------------------------------------

import tkinter as tk
from tkinter import ttk, messagebox


# Store portfolio data
portfolio = []


# Function to add a stock
def add_stock():

    stock_name = stock_name_entry.get().strip()
    quantity_text = quantity_entry.get().strip()
    price_text = price_entry.get().strip()

    # Check if fields are empty
    if stock_name == "" or quantity_text == "" or price_text == "":
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all fields."
        )
        return

    # Check quantity and price
    try:
        quantity = int(quantity_text)
        purchase_price = float(price_text)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Quantity must be a whole number and price must be a number."
        )
        return

    # Check positive values
    if quantity <= 0 or purchase_price <= 0:
        messagebox.showwarning(
            "Invalid Values",
            "Quantity and price must be greater than zero."
        )
        return

    # Calculate investment
    total_investment = quantity * purchase_price

    # Add stock to portfolio
    portfolio.append(
        {
            "name": stock_name,
            "quantity": quantity,
            "price": purchase_price,
            "total": total_investment
        }
    )

    # Add stock to table
    stock_table.insert(
        "",
        tk.END,
        values=(
            stock_name,
            quantity,
            f"₹{purchase_price:,.2f}",
            f"₹{total_investment:,.2f}"
        )
    )

    # Update total portfolio value
    update_total()

    # Clear input fields
    stock_name_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)


# Function to calculate total portfolio value
def update_total():

    total_value = 0

    for stock in portfolio:
        total_value += stock["total"]

    total_label.config(
        text=f"Total Portfolio Value: ₹{total_value:,.2f}"
    )


# Function to remove selected stock
def remove_stock():

    selected_item = stock_table.selection()

    if not selected_item:
        messagebox.showwarning(
            "No Selection",
            "Please select a stock to remove."
        )
        return

    # Get selected row
    item = selected_item[0]

    # Get row number
    row_number = stock_table.index(item)

    # Remove from portfolio list
    portfolio.pop(row_number)

    # Remove from table
    stock_table.delete(item)

    # Update total
    update_total()


# Function to clear entire portfolio
def clear_portfolio():

    if len(portfolio) == 0:
        messagebox.showinfo(
            "Portfolio Empty",
            "There are no stocks in the portfolio."
        )
        return

    result = messagebox.askyesno(
        "Clear Portfolio",
        "Are you sure you want to clear the portfolio?"
    )

    if result:
        portfolio.clear()

        for item in stock_table.get_children():
            stock_table.delete(item)

        update_total()


# ------------------------------------------
# Create main window
# ------------------------------------------

window = tk.Tk()

window.title("Stock Portfolio Tracker")
window.geometry("750x600")
window.resizable(False, False)


# ------------------------------------------
# Heading
# ------------------------------------------

heading = tk.Label(
    window,
    text="📈 Stock Portfolio Tracker",
    font=("Arial", 22, "bold")
)

heading.pack(pady=15)


description = tk.Label(
    window,
    text="Add your stocks and calculate your total investment.",
    font=("Arial", 11)
)

description.pack(pady=5)


# ------------------------------------------
# Input Frame
# ------------------------------------------

input_frame = tk.Frame(window)

input_frame.pack(pady=15)


# Stock Name
stock_name_label = tk.Label(
    input_frame,
    text="Stock Name:"
)

stock_name_label.grid(
    row=0,
    column=0,
    padx=5,
    pady=5
)

stock_name_entry = tk.Entry(
    input_frame,
    width=18
)

stock_name_entry.grid(
    row=0,
    column=1,
    padx=5,
    pady=5
)


# Quantity
quantity_label = tk.Label(
    input_frame,
    text="Quantity:"
)

quantity_label.grid(
    row=0,
    column=2,
    padx=5,
    pady=5
)

quantity_entry = tk.Entry(
    input_frame,
    width=12
)

quantity_entry.grid(
    row=0,
    column=3,
    padx=5,
    pady=5
)


# Purchase Price
price_label = tk.Label(
    input_frame,
    text="Purchase Price:"
)

price_label.grid(
    row=1,
    column=0,
    padx=5,
    pady=5
)

price_entry = tk.Entry(
    input_frame,
    width=18
)

price_entry.grid(
    row=1,
    column=1,
    padx=5,
    pady=5
)


# Add Stock Button
add_button = tk.Button(
    input_frame,
    text="Add Stock",
    font=("Arial", 10, "bold"),
    command=add_stock
)

add_button.grid(
    row=1,
    column=3,
    padx=5,
    pady=5
)


# ------------------------------------------
# Portfolio Table
# ------------------------------------------

columns = (
    "Stock",
    "Quantity",
    "Purchase Price",
    "Total Investment"
)

stock_table = ttk.Treeview(
    window,
    columns=columns,
    show="headings",
    height=12
)


stock_table.heading(
    "Stock",
    text="Stock"
)

stock_table.heading(
    "Quantity",
    text="Quantity"
)

stock_table.heading(
    "Purchase Price",
    text="Purchase Price"
)

stock_table.heading(
    "Total Investment",
    text="Total Investment"
)


stock_table.column(
    "Stock",
    width=150
)

stock_table.column(
    "Quantity",
    width=100
)

stock_table.column(
    "Purchase Price",
    width=150
)

stock_table.column(
    "Total Investment",
    width=180
)


stock_table.pack(
    padx=20,
    pady=15
)


# ------------------------------------------
# Buttons
# ------------------------------------------

button_frame = tk.Frame(window)

button_frame.pack(pady=5)


remove_button = tk.Button(
    button_frame,
    text="Remove Selected",
    command=remove_stock
)

remove_button.grid(
    row=0,
    column=0,
    padx=10
)


clear_button = tk.Button(
    button_frame,
    text="Clear Portfolio",
    command=clear_portfolio
)

clear_button.grid(
    row=0,
    column=1,
    padx=10
)


# ------------------------------------------
# Total Portfolio Value
# ------------------------------------------

total_label = tk.Label(
    window,
    text="Total Portfolio Value: ₹0.00",
    font=("Arial", 16, "bold")
)

total_label.pack(pady=15)


# Start application
window.mainloop()