   # list

              # append

ingredients = ["water", "milk", "black tea"]
ingredients.append("sugar")
print(f"ingredients are: {ingredients}")
ingredients.remove("water")
print(f"ingredients are: {ingredients}")


             # extend

spice_option = ["ginger","cardamom"]
chai_ingradient = ["water", "milk"]
chai_ingradient.extend(spice_option)
print(f"chai: {chai_ingradient}")


               # insert

chai_ingradient.insert(2, "black tea")
print(f"chai: {chai_ingradient}")

               #pop

last_added = chai_ingradient.pop()
print(f"chai: {chai_ingradient}")

              # reverse

chai_ingradient.reverse()
print(f"chai: {chai_ingradient}")

     # sorting

chai_ingradient.sort()
print(f"chai: {chai_ingradient}")


    # max-min
level = [1, 2, 3, 4, 5, 6]
print(f"max level: {max(level)}")
print(f"min level: {min(level)}")


      # operator overloading


base_liquid = ["water", "milk"]
extra_flavor = ["ginger"]

full_liquid_mix = base_liquid + extra_flavor
print(f"Liquid mix: {full_liquid_mix}")

strong_brew = ["black tea", "water"]*3
print(f"string brew: {strong_brew}")


# In Python,  creates a mutable sequence of bytes — essentially an editable array of integers between 0 and 255. 


raw_spice_data = bytearray(b"ginger")
raw_spice_data = raw_spice_data.replace(b"CINNA",b"card")
print(f"Bytes: {raw_spice_data}")

# convert into array by split

string = "tomato cucumber is my favourate"
list = string.split()
print(list)


