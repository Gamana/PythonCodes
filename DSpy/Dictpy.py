#Ordered, no duplicate keys values cab be duplicate, Mutable, index - keys

student = {
    "name":"Gamana",
    "age":23,
    "course":"CSE"
}
print(student, type(student), len(student))
#Access
print(student["age"])
print(student.get("name"))
student["grade"] = "A"
print(student)
#update
student["age"] = 25
student.update({"course":"ISE"})
print(student)

del student["course"]
print(student)

#pop() - its the value
age = student.pop("age")
print(student)
print(age)

#access
print(student.keys())
print(student.values())
print(student.items())

#duplicates
d = {
    1:"One",
    2: "Two",
    3:"Three",
    1:"four"
}
print(d)

#Remove
del student["name"]
student.pop("grade")
# student.pop() # not accepted
# student.popitem() # last elememt
student.clear()

print(student.__len__())
