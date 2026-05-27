def chai_customer():
    print("welcome ! what chai would you like ?")
    order  = yield   # jb tk yield ko value nhi milega tb tk wahi pause rhega. jb milega tb aage increase hoga
    
    while True:
        print(f"prepare: {order}")
        order = yield      # yaha par ye nhi rhega toh infinite loop create ho jayega

stall = chai_customer()
next(stall)    # start the generator


stall.send("masala chai")
stall.send("lemon chai")

# yield is a take data and give data