stu1 = "Gamana"
stu2 = "Abhi"
stu3 = "Chandu"
# List - Ordered, Homogenous/heterogenuous, duplicates allowed, Mutable
stu_list = ["Gamana", "Abhi", "Chandu","Gamana"]
stu_list[3] = "Nithin"
stu_list.append("Sharan")
stu_list.insert(1, "Geetha")
# stu_list.push("Ramesh")
stu_list.remove("Sharan")
del stu_list[2]
print(len(stu_list))
for names in stu_list:
    print(names)

stu_list.sort()
stu_list.reverse()
print(stu_list)
print(stu_list[3])

n = [3, 45, 7, 10, 4]
n.sort(reverse=True) #Descending Order
numbers = n.copy()
#Join 2 Lists
nlist = n + numbers
print(nlist)
print(numbers)
print(n)

#Python is dynamically
stu = "Gamana"
stu = 23
stu = 8.9
stu = True

stu = ["Gamana",23,8.9,True]
print(stu)
#Deletes entire list from memory
del stu
# print(stu)
#Unpack

li = [1 , 2, 3]
print(li, type(li))

a, *b = li
print(a) #1
print(b) #[2,3]

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
slice_6 = numbers[-3:]
print(slice_6)

mytuple = ("Gamana", "Chandu", "sharan")
print(mytuple, type(mytuple), len(mytuple))
print(mytuple[2])

age = (23,)
print(age , type(age))

mytuple = list(mytuple)
mytuple[2] = "Geetha"
print(mytuple)

