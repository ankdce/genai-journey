import csv

rows =[{"product": "Laptop", "price": 1000, "quantity": 5},
       {"product": "Mouse", "price": 20, "quantity": 50},
       {"product": "Keyboard", "price": 50, "quantity": 30}]

with open("products.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=["product", "price", "quantity"])
    writer.writeheader()
    writer.writerows(rows)

#read it back from csv file     
with open("products.csv", "r", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row)