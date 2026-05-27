class A:
    label =  "A: shubham"

class B(A):
    label = "B: versa"

class C(A):
    label = "C: ayushi"

class D(C, B):  # if we change result will also change
    pass

x = D()
print(x.label)