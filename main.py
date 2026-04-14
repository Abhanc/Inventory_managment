# Inventory Management System
# from data import load_sample_data

# inventory, product_ids, transactions = load_sample_data()

import json

def load_data():
    with open("data.json", "r") as file:
        data = json.load(file)
    
    inventory = {int(k): v for k, v in data["inventory"].items()}
    transactions = data["transactions"]
    product_ids = set(inventory.keys())

    return inventory, product_ids, transactions


def save_data(inventory, transactions):
    import json
    
    data = {
        "inventory": inventory,
        "transactions": transactions
    }
    
    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)


inventory, product_ids, transactions = load_data()

# Lambda for profit calculation (selling price - cost price)
profit_calc = lambda cp, sp, qty: (sp - cp) * qty


# Create Product
def add_product():
    global inventory, product_ids, transactions
    pid = int(input("Enter Product ID: "))
    
    if pid in product_ids:
        print("Product ID already exists!")
        return
    
    name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    cost_price = float(input("Enter Cost Price: "))
    selling_price = float(input("Enter Selling Price: "))
    
    inventory[pid] = {
        "name": name,
        "quantity": quantity,
        "cost_price": cost_price,
        "selling_price": selling_price
    }
    
    product_ids.add(pid)
  
    transactions.append(("ADD", pid, quantity))
    save_data(inventory, transactions)

    
    print("Product added successfully!")


# Add Stock
def add_stock():
    global inventory, product_ids, transactions
    pid = int(input("Enter Product ID: "))
    
    if pid not in inventory:
        print("Product not found!")
        return
    
    qty = int(input("Enter quantity to add: "))
    
    inventory[pid]["quantity"] += qty
    
    transactions.append(("ADD_STOCK", pid, qty))
    
    save_data(inventory, transactions)

    print("Stock updated!")


# Sell Product
def sell_product():
    global inventory, product_ids, transactions
    pid = int(input("Enter Product ID: "))
    
    if pid not in inventory:
        print("Product not found!")
        return
    
    qty = int(input("Enter quantity to sell: "))
    
    if inventory[pid]["quantity"] < qty:
        print("Not enough stock!")
        return
    
    inventory[pid]["quantity"] -= qty
    
    cp = inventory[pid]["cost_price"]
    sp = inventory[pid]["selling_price"]
    
    profit = profit_calc(cp, sp, qty)
    
    transactions.append(("SELL", pid, qty, profit))
    
    save_data(inventory, transactions)

    
    print(f"Product sold! Profit: {profit}")


# View Inventory
def view_inventory():

    global inventory, product_ids, transactions

    if not inventory:
        print("Inventory is empty!")
        return
    
    for pid, details in inventory.items():
        print(f"\nID: {pid}")
        print(f"Name: {details['name']}")
        print(f"Quantity: {details['quantity']}")
        print(f"Cost Price: {details['cost_price']}")
        print(f"Selling Price: {details['selling_price']}")


# View Transactions
def view_transactions():
    global inventory, product_ids, transactions
    if not transactions:
        print("No transactions yet!")
        return
    
    for t in transactions:
        print(t)


# Filter Sell Transactions using List Comprehension
def filter_sales():
    
    global inventory, product_ids, transactions

    sales = [t for t in transactions if t[0] == "SELL"]
    
    if not sales:
        print("No sales transactions found!")
        return
    
    print("\nSales Transactions:")
    for s in sales:
        print(s)


# Menu
def menu():
    while True:
        print("\n--- Inventory Management System ---")
        print("1. Add Product")
        print("2. Add Stock")
        print("3. Sell Product")
        print("4. View Inventory")
        print("5. View Transactions")
        print("6. Filter Sales Transactions")
        print("7. Exit")
        
        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            add_product()
        elif choice == 2:
            add_stock()
        elif choice == 3:
            sell_product()
        elif choice == 4:
            view_inventory()
        elif choice == 5:
            view_transactions()
        elif choice == 6:
            filter_sales()
        elif choice == 7:
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


# Run Program
menu()