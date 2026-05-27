#   Dictionary

chai_order = dict(type="Masala Chai", size="Large", Sugar=2)
print(f"chai order: {chai_order}")

# another way

chai_recipe = {}
chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"

print(f"Recipe base: {chai_recipe['base']}")
print(f"Recipe: {chai_recipe}")
# del chai_recipe['liquid']
# print(f"Recipe: {chai_recipe}")


print(f"Is sugar in the order? {'sugar' in chai_order}")


chai_order = {"type": "Ginger chai", "size": "Medium", "Sugar": 1}

# print(f"Order details (key): {chai_order.keys()}")
# print(f"Order details (value): {chai_order.values()}")
# print(f"Order details (items): {chai_order.items()}")


last_item = chai_order.popitem()
print(f"Removed last item: {last_item}")


extra_spices = {"cardamom": "crushed", "ginger": "sliced"}
chai_recipe.update(extra_spices)
print(f"updated chai recipr: {chai_recipe}")


customer_note = chai_order.get("size" , "No Note")
print(f"customer_note is: {customer_note}")
