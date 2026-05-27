names = ["shubham","versa","neha","sanjan"]

bills = [100,102,300,500]

for name , amount in zip(names, bills):
    print(f"{name} paid {amount} rupees")