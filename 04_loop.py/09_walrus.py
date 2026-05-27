# value = 13
# remainder = value % 5
# if remainder:
#     print(f"Not divisible, remainder is {remainder}")


# walrus operator (spread operator)



# value = 13 
# if (remainder := value % 5):
#     print(f"Not divisible, remainder is {remainder}")






# available_size = ["small", "medium", "large"]

# if (request_size := input("Enter your chai cuo size: ")) in available_size:
#     print(f"serving {request_size} chai")
# else:
#     print(f"size is unavailable - {request_size}")



flavors = ["masala", "ginger", "lemon", "mint"]
print("Available flavors: ",flavors)

while (flavor := input("choose your flavor: ")) not in flavors:
    print(f"sorry, {flavor} is not available")

print(f"you choose {flavor} chai")