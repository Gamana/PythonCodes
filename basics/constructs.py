# Write a program to check if a given number is positive.
# If it is positive, print "Positive number".

num = 10
if num > 0:
    print("Positive number")


#Write a program to check if a student has passed an exam.
# Passing marks = 40

marks = 75
if marks >= 40:
    print("Student passed the exam")

#Write a program to check whether a number is even or odd.

num = 7
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


#Write a program to check whether a person is eligible to vote.
# (Eligible if age >= 18)

age = 16
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")


#Write a program to check whether a number is positive or negative.

num = -4
if num >= 0:
    print("Positive")
else:
    print("Negative")


# Write a program to determine the grade of a student based on marks.
# 90 and above -> A
# 75 to 89 -> B
# 60 to 74 -> C
# below 60 -> Fail

marks = 72
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")


#Write a program to determine the type of triangle based on sides.
# All sides equal → Equilateral
# Two sides equal → Isosceles
# All sides different → Scalene

a, b, c = 5, 5, 5
if a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")


#Write a program to display the largest of three numbers.

x, y, z = 12, 45, 30
if x > y and x > z:
    print("Largest:", x)
elif y > z:
    print("Largest:", y)
else:
    print("Largest:", z)


#Nested If
#Write a program to check if a number is positive.
# If it’s positive, then check if it’s even or odd.

num = 8
if num > 0:
    print("Positive number")
    if num % 2 == 0:
        print("Even number")
    else:
        print("Odd number")
else:
    print("Negative number")

#Write a program that checks if the username is "admin".
# If yes, then check if the password is "1234".
# If both match, print "Login Successful".
# Otherwise, print appropriate messages.

username = "admin"
password = "1234"

if username == "admin":
    if password == "1234":
        print("Login Successful")
    else:
        print("Incorrect Password")
else:
    print("Invalid Username")

#Write a program to display the day of the week using numbers.
# 1 → Monday, 2 → Tuesday, ..., 7 → Sunday

day = 4
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day number")

# Write a program that displays messages based on user input:
# 'a' → "Add"
# 'b' → "Browse"
# 'c' → "Cancel"
# anything else → "Invalid option"
choice = 'b'

match choice:
    case 'a':
        print("Add")
    case 'b':
        print("Browse")
    case 'c':
        print("Cancel")
    case _:
        print("Invalid option")

#LOOPING / ITERATIVE STATEMENTS

# ===============================================
# 🔁 LOOPING STATEMENTS IN PYTHON
# ===============================================
# Loops are used to repeat a block of code multiple times.
# There are two main loops in Python:
# 1️⃣ for loop
# 2️⃣ while loop
# Also, there are control statements like break, continue, and pass.
# ===============================================


# -------------------------------
# 1️⃣ FOR LOOP
# -------------------------------

# Q1: Write a program to print numbers from 1 to 5 using a for loop.

# ✅ Solution:
for i in range(1, 6):
    print(i)


# Q2: Write a program to print even numbers between 1 and 10.

# ✅ Solution:
for i in range(1, 11):
    if i % 2 == 0:
        print(i)


# Q3: Write a program to print the square of numbers from 1 to 5.

# ✅ Solution:
for i in range(1, 6):
    print("Square of", i, "is", i * i)


# Q4: Write a program to display the multiplication table of a number.

# ✅ Solution:
num = 3
for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# -------------------------------
# 2️⃣ WHILE LOOP
# -------------------------------

# Q5: Write a program to print numbers from 1 to 5 using a while loop.

# ✅ Solution:
i = 1
while i <= 5:
    print(i)
    i += 1


# Q6: Write a program to find the sum of first 10 natural numbers.

# ✅ Solution:
i = 1
total = 0
while i <= 10:
    total += i
    i += 1
print("Sum of first 10 numbers is:", total)


# Q7: Write a program to print numbers from 10 down to 1 using a while loop.

# ✅ Solution:
i = 10
while i >= 1:
    print(i)
    i -= 1


# Q8: Write a program to count the number of digits in a given number.

# ✅ Solution:
num = 12345
count = 0
while num > 0:
    num //= 10
    count += 1
print("Number of digits:", count)


# -------------------------------
# 3️⃣ NESTED LOOP
# -------------------------------

# Q9: Write a program to print a simple pattern using nested for loops.
# Output:
# *
# * *
# * * *

# ✅ Solution:
for i in range(1, 4):
    for j in range(i):
        print("*", end=" ")
    print()


# Q10: Write a program to print the multiplication table for numbers 1 to 3.

# ✅ Solution:
for i in range(1, 4):
    print("Table of", i)
    for j in range(1, 6):
        print(i, "x", j, "=", i * j)
    print()


# -------------------------------
# 4️⃣ LOOP CONTROL STATEMENTS
# -------------------------------

# Q11: Write a program that prints numbers from 1 to 10,
# but stops when it reaches 6 using break.

# ✅ Solution:
for i in range(1, 11):
    if i == 6:
        break
    print(i)


# Q12: Write a program that prints numbers from 1 to 10,
# but skips printing 5 using continue.

# ✅ Solution:
for i in range(1, 11):
    if i == 5:
        continue
    print(i)


# Q13: Write a program using pass inside a loop.
# (Print numbers greater than 3, do nothing for numbers <= 3.)

# ✅ Solution:
for i in range(1, 6):
    if i <= 3:
        pass
    else:
        print(i)


# -------------------------------
# 5️⃣ REAL-LIFE EXAMPLES
# -------------------------------

# Q14: Write a program to find the factorial of a number using a loop.

# ✅ Solution:
num = 5
fact = 1
for i in range(1, num + 1):
    fact *= i
print("Factorial of", num, "is", fact)


# Q15: Write a program to reverse a number using a while loop.

# ✅ Solution:
num = 1234
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10
print("Reversed number:", rev)

