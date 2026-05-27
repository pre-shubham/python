class customError(Exception):
    pass

def make_chai(milk, sugar):
    if milk == 0 or sugar == 0:
        raise customError("things are not present...")
    print("chai is ready...")

print(make_chai(2, 0))