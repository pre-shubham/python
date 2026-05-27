obj = {
    "fruit": "mango",
    "animal": "cat",
    "human": "man"
}

try:
    obj["humans"]
except KeyError:
    print("there may me key error")

print("Ab sab khuh thik hai")