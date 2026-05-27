flavours = ["Ginger", "out of stock", "lemon", "discontinued", "tulsi"]

for flavour in flavours:
    if flavour == "out of stock":
        continue
    if flavour == "discontinued":
        print(f"{flavour} item foumd")
        break

print(f"out side of loop")