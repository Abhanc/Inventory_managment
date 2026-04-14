def load_sample_data():
    inventory = {
        101: {"name": "Laptop", "quantity": 10, "cost_price": 40000, "selling_price": 50000},
        102: {"name": "Mouse", "quantity": 50, "cost_price": 200, "selling_price": 350},
        103: {"name": "Keyboard", "quantity": 30, "cost_price": 500, "selling_price": 800}
    }

    product_ids = {101, 102, 103}

    transactions = [
        ("ADD", 101, 10),
        ("ADD", 102, 50),
        ("ADD", 103, 30)
    ]

    return inventory, product_ids, transactions