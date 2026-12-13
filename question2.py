#gives same ID's
a=10
b=10
print(id(a))
print(id(b))

#gives different ID's
a=[10]
b=[10]
print(id(a))
print(id(b))