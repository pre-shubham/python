
 # generator is similar to function just difference 
 # function is used to memory but in function in (yield) keyword referenc
 # and pause 


def serve_chai():
    yield "cup 1: Masala chai"
    yield "cup 2: Ginger chai"
    yield "cup 3: Elaichi chai"

stall = serve_chai()

# for cup in stall:
#     print(cup)

def get_chai_list():
    return ["cup 1", "cup 2", "cup 3"]


# grnerator function

def get_chai_gen():
    yield "cup 1"
    yield "cup 2"
    yield "cup 3"

chai = get_chai_gen()     # chai contain address of function
print(next(chai))         # next is a key word it just go into the address print value and then pause next call start again that point where it is pause
# print(next(chai))
# print(next(chai))
# print(next(chai))       # gives error
