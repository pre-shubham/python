age = int(input("age "))
if age >= 21:
        salary = int(input("salary "))
        if salary >= 25000:
            print("Eligible for loan")
        else:
            print( "Not eligible: Income too low")
else:
        print("Not eligible: Age must be 21 or above")