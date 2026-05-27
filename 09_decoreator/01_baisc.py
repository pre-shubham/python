def decorator(fun):     # It take a function as argument
    def wrapper():
        print("Before the funct run")
        fun()
        print("After the funct run")

    return wrapper
@decorator
def function():
    print("shubham")

function()