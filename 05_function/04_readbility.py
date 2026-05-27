def calculate_bil(cups, price_per_cup):
    return cups * price_per_cup

total_money = calculate_bil(int(input("how many cup needs: ")),int(input("which price of cups need: ")))
print(f"total_bill: {total_money}")