device_status = "Active"
temp = 38

if device_status == "Active":
    if temp >= 35:
        print("High temperature alert!")
    else:
        print("temperature is normal")
else:
    print("Devices is offline")