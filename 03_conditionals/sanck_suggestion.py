snack = input("Enter your preferred snack: ").lower()    # input keyword

# print(f"user said: {snack}")

if snack == "cookies" or snack == "samosa":
    print(f"Great choice! we'll serve you {snack}")
else:
    print("sorry, we only serve cookies or samosa with tea ")