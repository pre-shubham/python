menu = [
    "Masala chai",
    "Ice Lemon tea",
    "Green Tea",
    "Ice peach Tea",
    "Ginger chai"
]

iced_tea = [tea for tea in menu if "Ice" in tea]
 # first tea is a variable to kept it if condition is true   -> tea  = expression
 # second tea is a veriable  to itrable  ->  tea = item
 # third are also   -> condition
                                                 
ice = [tea for tea in menu if len(tea)>1]
print(iced_tea)
print(ice)