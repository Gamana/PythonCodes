s1 = "Hello"
s2 = s1 + "world"
print(s1)
print(s2)

s1 = "python"
s2 = "python"
print(s1 is s2)

s1 = "hello"
print(s1)
s1 = s1 + "world"
print(s1, id(s1))

#is - pointer same object
#== - content or values
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b) #true 
print(a is c)  #false
print(a == c) #true
