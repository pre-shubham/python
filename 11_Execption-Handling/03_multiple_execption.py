def process_order(item, amount):
    try:
        price = {"massala": 20}[item]
        cost = price * amount
        print(f"total cost {cost} is ....")

    except KeyError:
        print("sorry that chai is not in menu")
    except ValueError:
        print("Quienty must be number")

process_order("ginger", 3)
process_order("massala", 3)
process_order("massala", "three")  # overloading