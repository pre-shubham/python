class TeaLeaf:
    def __init__(self, age):
        self._age = age

    @property
    def age(self):
        return self._age + 2
    
    @age.setter
    def age(self, age):
        if 1 <= age <= 5:
            self._age = age
        else:
            raise ValueError("you put the wrong value")
        
leaf = TeaLeaf(6)
print(leaf.age)

leaf.age = 7
print(leaf.age)



# class assiment

# Car.get_details()
#        │
#        ▼
#  Calls super().get_details()
#        │
#        ▼
#  Vehicle.get_details()
#    └─> returns "Brand: Honda, Model: Civic,
#                 Engine: 200 HP Engine,
#                 Rental Price: 700"
#        │
#        ▼
#  Back to Car.get_details()
#    └─> appends ", Seats: 5"
#        │
#        ▼
#  Final Output:
#  "Brand: Honda, Model: Civic,
#   Engine: 200 HP Engine,
#   Rental Price: 700, Seats: 5"