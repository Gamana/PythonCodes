# Write a program to check if a given number is positive.
# If it is positive, print "Positive number".
num = 10
if num > 0:
    print("Positive number")

#Write a program to check if a student has passed an exam.
# Passing marks = 40
marks = 50
if (marks >=40):
    print("Student passed the exam")

#Write a program to check whether a number is even or odd.
num = 10
if num % 2 == 0: 
    print("Even number") 
else: 
    print("Odd number") 

#Write a program to check whether a person is eligible to vote.
# (Eligible if age >= 18)
age = 23
if age >= 18:
    print("Eligible for voting")
else:
    print("Not eligible")

#Write a program to check whether a number is positive or negative.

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
x, y, z = 10, 20, 30
if x > y and x > z:
    print("Largest:", x)
elif y > z:
    print("Largest:", y)
else:
    print("Largest:", z)

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
z = int(input("Enter third number: "))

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

#match
#Write a program to display the day of the week using numbers.
# 1 → Monday, 2 → Tuesday, ..., 7 → Sunday
day = int(input("Enter a number (1–7): "))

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

choice = input("Enter your choice (a/b/c): ").lower()

match choice:
    case 'a':
        print("Add")
    case 'b':
        print("Browse")
    case 'c':
        print("Cancel")
    case _:
        print("Invalid option")


# Practice Questions on for loop, while loop, nested loops,
# and loop control statements.
# ===============================================

# -------------------------------
# FOR LOOP
# -------------------------------

# Q1: Write a program to print numbers from 1 to 5 using a for loop.

# Q2: Write a program to print even numbers between 1 and 10.

# Q3: Write a program to print the square of numbers from 1 to 5.

# Q4: Write a program to display the multiplication table of a number.


# -------------------------------
# WHILE LOOP
# -------------------------------

# Q5: Write a program to print numbers from 1 to 5 using a while loop.

# Q6: Write a program to find the sum of first 10 natural numbers.

# Q7: Write a program to print numbers from 10 down to 1 using a while loop.

# Q8: Write a program to count the number of digits in a given number.


# -------------------------------
# NESTED LOOP
# -------------------------------

# Q9: Write a program to print the following pattern using nested for loops:
# Output:
# *
# * *
# * * *

# Q10: Write a program to print the multiplication table for numbers 1 to 3.


# -------------------------------
# LOOP CONTROL STATEMENTS
# -------------------------------

# Q11: Write a program that prints numbers from 1 to 10,
# but stops when it reaches 6 using break.

# Q12: Write a program that prints numbers from 1 to 10,
# but skips printing 5 using continue.

# Q13: Write a program using pass inside a loop.
# (Print numbers greater than 3, do nothing for numbers <= 3.)


# -------------------------------
# REAL-LIFE EXAMPLES
# -------------------------------

# Q14: Write a program to find the factorial of a number using a loop.

# Q15: Write a program to reverse a number using a while loop.
