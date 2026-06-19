import sys

num = int(input("Enter a number: "))

print("Data Type =", type(num))
print("Memory Address =", id(num))
print("Size in Bytes =", sys.getsizeof(num))