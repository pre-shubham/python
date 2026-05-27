class chai:
    temp = 'hot'
    strength = 'strong'


cutting = chai()
print(f"cutting chai: {cutting.temp}")

cutting.temp = 'mild'

print("After changing", cutting.temp)
print("Direct see the class", chai.temp)

del cutting.temp

print("After deleting cutting temp", cutting.temp)  # After delete temp of obj it fall back to class attribute object, if it is not present in class give error