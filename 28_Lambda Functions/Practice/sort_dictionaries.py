# Sort dictionaries using lambda.

items = [{"name": "Pen", "price": 15}, {"name": "Pencil", "price": 5}]
ordered = sorted(items, key=lambda item: item["price"])

for item in ordered:
    print(item["name"], item["price"])
