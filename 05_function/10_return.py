# def chai_order():
#     print("my name is versa")
#     # return "my name is khan"

# return_value = chai_order()
# print(return_value)


# Nothing -> implicity return None
def idle_chaiwala():
    pass

print(idle_chaiwala())

# multiple value

def sold_cup():
    return 120

total = sold_cup()
print(total)


# early from a function

def chai_status(cup_left):
    if cup_left == 0:
        return "sorry, chai over"
    return "chai is ready"
    print("chai")

print(chai_status(0))
print(chai_status(5))


        # multiple

def chai_report():
    return 100, 20 , 30 # sold, remaining

sold, remaining, not_paid = chai_report()
print("sold: ", sold)
print("Remaine", remaining)
print(not_paid)
