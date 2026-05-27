def Age_in_min(year):
    Day = 365.25 
    Hour = 24 
    Min = 60 

    total_day = Day * year
    total_Hour = total_day * Hour
    total_Min = total_Hour * Min

    return round(total_day), round(total_Hour), round(total_Min)

while True:
    try:
        age = float(input("Enter the age in year: "))
        Day, Hour, Min = Age_in_min(age)

        print("\n you are approx:")
        print(f" - {Day} day old ")
        print(f" - {Hour} day old ")
        print(f" - {Min} day old ")

        again = input("would you like you again? (y/n): ").strip().lower()

        if again != "y":
            print("Good bye")
            break

    except:
        print("Please inter the valid number")
