# daily_sales = [5, 10, 12, 7, 3, 8, 9, 15]

# total_cup = sum(sale for sale in daily_sales if sale > 5)
# print(total_cup)


items = [
        {"name": "Notebook", "price": 250, "category": "Stationery"},
        {"name": "Pen", "price": 100, "category": "Stationery"},
        {"name": "Bag", "price": 1200, "category": "Accessories"},
        {"name": "Bottle", "price": 400, "category": "Utensils"},
    ]

Name_of_product = [object['name'] for object in items  if object['price']< 500]
print(Name_of_product)