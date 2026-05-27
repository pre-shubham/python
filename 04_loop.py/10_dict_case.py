users = [
    {"id": 1, "total": 100, "coupon": "P20"},
    {"id": 2, "total": 200, "coupon": "F10"},
    {"id": 3, "total": 300, "coupon": "F50"}
]


discount = {
    "P20": (0.5, 0),
    "F10": (0.4, 0),
    "F50": (0, 10)
}


for user in users:
    percent, fixed = discount.get(user["coupon"], (0, 0))
    discount = user["total"] * percent + fixed
    print(f"{user["id"]} paid {user["total"]} and got discount for next visit of rupees {discount}")