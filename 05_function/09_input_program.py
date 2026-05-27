# # chai = "ginger chai"

# # def prepare_chai(order):
# #     print("preparing ", order)

# # prepare_chai(chai)
# # print(chai)


# chai = [1,2,4,5,6]

# def edit_chai(cup: list[int]):
#     cup[1] = 43

# edit_chai(chai)
# print(chai)


# def make_chai(tea, milk, sugar):
#     print(tea, milk, sugar)

# make_chai("Darjeeling","yes","Low") #positional
# make_chai(tea = "green", sugar = "medium", milk = "no")  # keywords


# def special_chai(*ingredients, **extras):  # 1 is *arge = "return tupli" 2nd is kwarge = set
#     print("Ingredients", ingredients)
#     print("Extras", extras)

# special_chai("ginger", "cardmom", sweetener = "Honey", foam = "yes")



# # def chai_order(order=[]):
# #     order.append("Masalla")
# #     print(order)



# def chai_order(order=None):
#     if order is None:
#         order = []
#     print(order)

# chai_order()
# chai_order()







# def list_items(*args: str):
#     print(f"tuple{args}")
#     for item in args:
#         print(f"- {item}")

# list_items("Apple", "Banana", "Cherry")



# def show_prices(**kwargs: float):
#     print(f"set: {kwargs}")
#     for product, price in kwargs.items():
#         print(f"{product}: ${price:.2f}")

# show_prices(apple=1.2, banana=0.5, cherry=2.0)



def generate_invoice(customer_name: str = "Guest", *items: str, **charges: float):
    print(f"Invoice for {customer_name}")
    print("Items:")
    for item in items:
        print(f" - {item}")
    print("Charges:")
    for charge_name, amount in charges.items():
        print(f" {charge_name}: ${amount:.2f}")

# Example calls
generate_invoice("Alice", "Laptop", "Mouse", tax=50.0, discount=20.0)

generate_invoice("Guest", "Book", shipping=10.0)