class chai:
    size = 150

    def describe(self):
        return f"A {self.size}ml chai cup"

cup = chai()

print('cup :', cup.describe())
# print('chai :', chai.describe())  # give error
print('chai :', chai.describe(cup)) # when put cup not give error 


cup_two = chai()

cup_two.size = 100
print(chai.describe(cup_two))