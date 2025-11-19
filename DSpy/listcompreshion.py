#to double

lst = [1, 2, 3]
dbl_lst = []
for num in lst:
    dbl_lst.append(num * 2)
print(f"Original array {lst}")
print(f"Doubled array {dbl_lst}")

lst = [1, 2, 3]
dbl_lst = [num * 2 for num in lst]
print(f"Original array {lst}")
print(f"Doubled array {dbl_lst}")

#Even numbers
lst1 = [1, 2, 3, 4 ,5]
even_numbers = [num for num in lst1 if num % 2 == 0]
print(even_numbers)

evn = []
for n in lst1:
    if n%2 == 0:
        evn.append(n)
        print(evn)

#shortnames
names = ['John', 'Alex', 'Catherine', 'Bob', 'Eve']
shortnames = []
for name in names:
    if len(name) < 5:
        shortnames.append(name)
        print(shortnames)


