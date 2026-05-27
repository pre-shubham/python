def serve_chai():
    chai_type = "masala" # local scope
    print(f"Inside function {chai_type}")

chai_type = "lemon"
serve_chai()
print(f"outside function: {chai_type}")



def chai_counter():
    chai_order = "lemom"  #enclosing scope

    def print_order():
        chai_order = "ginger"
        print("Inner:", chai_order)
    print_order()
    print("outer: ", chai_order)

chai_order = "tulsi" # global
chai_counter()
print("global: ", chai_order)
