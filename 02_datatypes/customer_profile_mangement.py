customer = {
    "name": "john Doe",
    "age": 32,
    "city": "New York"
}
print(f"dictionary: {customer}")

updated_email = customer["email"] = "itsshubham"
updated_phone = customer["phone"] =  809696836
print(f"updated_email: {updated_email}")
print(f"updated_phone{updated_phone}")
print(f"dictionary: {customer}")
print(f"name: {customer.get("name")}")
print(f" city: {customer.get("city")}")
print(f"Is email is exists?: {'email' in customer}")
del_age = customer.pop("age")
print(f"Age: {del_age}")
print(f"dictionary of (key): {customer.keys()}") 
print(f"dictionary of (value): {customer.values()}") 
print(f"dictionary of (item): {customer.items()}") 
# last_pair = del customer["phone"]
# print(f"last_pair: {last_pair}")
unknow = customer.get('country')
print(f"unknow: {unknow}")
updated_address = customer["address"] = "221B Baker Street"
print(f"dictionary: {customer}")

