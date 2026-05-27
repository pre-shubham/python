              # string is immutable -> only create a new refrance

chai_type = "Ginger chai"
customer_name = "shubham"
print(f"order for {customer_name} : {chai_type} please!")

chai_description = "Aromatic and Bold more"
print(f"first word: {chai_description[0:8]}")
print(f"first word: {chai_description[:8]}")


print(f"first word: {chai_description[0:8:2]}") # after 8 given 2 means skip alternate
print(f"first word: {chai_description[12:]}")

    # -1 is negative index it is reverse the sentence it is shorthand notation
print(f"first word: {chai_description[::-1]}") 


  # encoded-decoded the special character


label_text = "chai Spécial"
encoded_label = label_text.encode(encoding="ascii",errors="backslashreplace")
print(f"Non Encoded label: {label_text}")
print(f"Encoded label: {encoded_label}")
Decoded_label = encoded_label.decode("utf-8")
print(f"Decoded label: {Decoded_label}")
