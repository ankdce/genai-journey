import csv

orders = [
    {"order_id": 1, "customer": "Ava", "product": "Notebook", "quantity": 2, "unit_price": 5.00, "order_date": "2026-01-03"},
    {"order_id": 2, "customer": "Ben", "product": "Pen",      "quantity": 5, "unit_price": 1.50, "order_date": "2026-01-06"},
    {"order_id": 3, "customer": "Ava", "product": "Pen",      "quantity": 3, "unit_price": 1.50, "order_date": "2026-01-12"},
    {"order_id": 4, "customer": "Cara", "product": "Backpack", "quantity": 1, "unit_price": 30.00, "order_date": "2026-02-02"},
    {"order_id": 5, "customer": "Ben", "product": "Notebook", "quantity": 4, "unit_price": 5.00, "order_date": "2026-02-05"},
    {"order_id": 6, "customer": "Ava", "product": "Backpack", "quantity": 1, "unit_price": 30.00, "order_date": "2026-02-14"},
    {"order_id": 7, "customer": "Dan", "product": "Pen",      "quantity": 8, "unit_price": 1.50, "order_date": "2026-02-20"},
    {"order_id": 8, "customer": "Cara", "product": "Notebook", "quantity": 3, "unit_price": 5.00, "order_date": "2026-03-01"},
]

with open("orders.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["order_id", "customer", "product", "quantity", "unit_price", "order_date"]
    )
    writer.writeheader()
    writer.writerows(orders)

print("Created orders.csv")
