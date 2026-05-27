class alwaysError(Exception): pass

def bill(flavor, cup):
    menu = {"ginger": 20, "clove": 30, "simple_chai": 10, "green_tea": 50}
    try:
        if flavor not in menu:
            raise alwaysError("This flavor is not present in menu...")
        if not isinstance(cup, int):
            raise ValueError("Please input correct number of cup.")
        total = menu[flavor] * cup
        print(f"your bills please: {total}")
        
    except Exception as e:
        print("Error:", e)
    finally:
        print("please visit next time!")

bill("ginger", 3)
bill("ginger", "nine")
bill("mint", 1)








# Code	Meaning	Result
# isinstance(3, int)	Is 3 an integer?	True
# isinstance("nine", int)	Is "nine" an integer?	False
# isinstance(3.5, int)	Is 3.5 an integer?	False
# isinstance(True, int)	Is True an integer?	True (because bool is a subclass of int)
# isinstance(3, (int, float))	Is 3 either int or float?	True