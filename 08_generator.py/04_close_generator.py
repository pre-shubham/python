def local_chai():
    yield "special chai"
    yield "ginger chai"

def special_chai():
    yield "apple"
    yield "coffe"

def full_menu():
    yield from local_chai()
    yield from special_chai()

# for chai in full_menu():
#     print(chai)


def chai_stall():
    try:
        while True:
            order = yield "witing for order"
            print(f"{order}")
    except:
        print("stall is close")


stall = chai_stall()
print(next(stall))
stall.send("papari")
stall.close()  #clean up
