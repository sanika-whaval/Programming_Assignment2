from sys import getsizeof

a = 10
b = 3.14
c = "Python"
d = [10, 20, 30]

print("Integer:", getsizeof(a))
print("Float:", getsizeof(b))
print("String:", getsizeof(c))
print("List:", getsizeof(d))