a=10
b=10

print("Adderess of a (id(a)): {id(a)}")
print("Adderess of b (id(b)): {id(b)}")

if id (a) == id (b):
    print("Varibles points to Same memory objecgts.\n")
else:
    print("variables points to different objects.\n")


X=[10]
y=[10]

print("Address of x (id(x)): {id(x)} ")
print("Address of y (id(y)): {id(y)} ")
if id (X) == id (y):

    print("Varibles points to Same memory objecgts.")
else:
    print("variables points to different objects.")

