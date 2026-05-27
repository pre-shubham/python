
def decorator_name(func):
    def wrapper(*args, **kwargs):
        print("Before execution")
        result = func(*args, **kwargs)
        return result
        print("After execution")
    return wrapper

@decorator_name
def add(a, b):
    return a + b

print(add(5, 3))
    