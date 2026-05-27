favourite_chai = [
    "Masala chai", "Green Tea", "Masala Chai",
    "Lemon Tea", "Green Tea", "Elaichi"
]
unique_chais = {chai for chai in favourite_chai}  # not gives unique chai
unique_chai = {chai for chai in favourite_chai if len(chai) > 10}
# print(unique_chai)
# print(unique_chais)


recipes = {
    "Masala chai": ["ginger","cardamom","clove"],
    "Elaichi chai": ["cardamom", "Milk"],
    "spicy chai": ["ginger", "black pepper", "clove"]
}

unique_spices = {spice for ingredient in recipes.values() for spice in ingredient}
print(unique_spices)