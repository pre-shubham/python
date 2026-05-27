def pure_add(a: int,b: int):
    return a + b
    



counter = 0
def impure_increment():
    global counter
    counter = counter + 1
    return counter
    


def factorial_recursive(n):
     if n == 0 or n == 1:
         return n
     return n*factorial_recursive(n-1)
     
print(factorial_recursive(5))
     
   
   
def squre_list(nums: list[int]):
       return list(map(lambda num: num ** 2, nums ))