 # pure function

def pure_function(cups):
    return cups*10



# impure function it is aviodeable

total_chai = 0

def impure_chai(cups):
    global total_chai
    total_chai += cups



# Recursive function

# def pour_chai(n):
#     if n==0:
#         return "All cups poured"
#     print(n)
#     return pour_chai(n-1)

# print(pour_chai(5))



#   lambda (Anonymous funtion, bina naam wala function)

chai_types = ["light", "kadak","ginger","kadak"]

strong_chai = list(filter(lambda chai: chai=="kadak", chai_types))
print(strong_chai)
strong_chai = list(filter(lambda chai: chai!="kadak", chai_types))
print(strong_chai)






# Function	Purpose	Example	Output
# map()	Applies a function to each element of an iterable	list(map(lambda x: x*2, [1,2,3]))	[2,4,6]
# filter()	Filters elements based on a condition (function returns True/False)	list(filter(lambda x: x%2==0, [1,2,3,4]))	[2,4]
# reduce() (from functools)	Reduces iterable to a single value by repeatedly applying a function	reduce(lambda x,y: x+y, [1,2,3,4])	10
# zip()	Combines multiple iterables element-wise into tuples	list(zip([1,2,3], ['a','b','c']))	[(1,'a'), (2,'b'), (3,'c')]
# enumerate()	Adds an index to each element of an iterable	list(enumerate(['a','b','c']))	[(0,'a'), (1,'b'), (2,'c')]
# sorted()	Returns a sorted list from any iterable	sorted([3,1,2])	[1,2,3]
# any()	Returns True if any element is True	any([0, False, 5])	True
# all()	Returns True if all elements are True	all([1, True, 5])	True