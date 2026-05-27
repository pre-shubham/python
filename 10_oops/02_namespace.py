class chai:
    origin = "india"

print(chai.origin)

chai.is_hot = True

print(chai.is_hot)

massal = chai()
print(f"Massal: {massal.origin}")
print(f"Massal: {massal.is_hot}")

massal.is_hot = False
massal.flavour = 'vanila'

print(f"massal: {massal.is_hot}")
print("class", chai.is_hot)
print(f"Flavour: {massal.flavour}" )