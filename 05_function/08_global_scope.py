chai_type = "plain"

def front_desk():
    chai_type = "ginger"
    def kitchen():
        global chai_type
        chai_type = "irani"
    kitchen()
    print(chai_type)

front_desk()
print("final global chai: ",chai_type)