# # Prompt the user to enter their purchase amount
# purchase_amount = float(input())

# # Check if the customer is eligible for a discount
# if purchase_amount >= 100:
#     print("Congratulations! You are eligible for a discount.")


# -------------------------------------------


# # Prompt the user to enter their membership status
# membership_status = input()

# # Check membership status using if-else statement
# if membership_status.lower() == "yes":
#     print("You are eligible for a membership discount.")
# else:
#     print("You are not eligible for a membership discount.")

# --------------------------------------------------------------

# # Prompt the user to enter their score
# score = int(input())

# # Determine grade using if-elif-else statement
# if score >= 90:
#     print("Grade: A")
# elif score >= 80:
#     print("Grade: B")
# elif score >= 70:
#     print("Grade: C")
# elif score >= 60:
#     print("Grade: D")
# else:
#     print("Grade: F")

# -------------------------------------------------

'''
# Prompt the user to enter a number and store it in N
N = int(input())

# Initialize total_sum to 0
total_sum = 0

# Use a for loop to iterate from 1 to N
for i in range(1, N + 1):
    # Add the current value of i to total_sum
    total_sum += i

# Print the total_sum
print(f"The sum of the first {N} natural numbers is {total_sum}")

--------------------------------------------------------

Print Fibonacci Sequence

# Prompt the user to enter the number of terms and store it in N
N = int(input())

# Initialize the first two terms of the Fibonacci sequence
a, b = 0, 1

# Use a for loop to iterate and generate the Fibonacci sequence up to N terms
for i in range(N):
    # Print the current term
    print(a)
    # Update the terms
    a, b = b, a + b

    0 1 2 3 5 8 13

    ------------------------------------------
Sum of digits

# Prompt the user to enter a number and store it in num
num = int(input())

# Initialize a variable to keep track of the sum of the digits
sum_of_digits = 0

# Use a while loop to iterate and calculate the sum of the digits
while num > 0:
    digit = num % 10  # Get the last digit
    sum_of_digits += digit  # Add the digit to the sum
    num = num // 10  # Remove the last digit from the number

# Print the sum of the digits
print(f"The sum of the digits is {sum_of_digits}")


----------------------------------------------------
Reverse a number

# Prompt the user to enter a number and store it in num
num = int(input())

# Initialize a variable to keep track of the reversed number
reversed_num = 0

# Use a while loop to iterate and reverse the digits of the number
while num > 0:
    digit = num % 10  # Get the last digit
    reversed_num = reversed_num * 10 + digit  # Add the digit to the reversed number
    num = num // 10  # Remove the last digit from the number

# Print the reversed number
print(f"The reversed number is {reversed_num}")

----------------------------------------------------------------

Product of All Even Numbers
# Initialize a variable to keep track of the product
product_total = 1

# Initialize a counter to start from 2 (first even number)
counter = 2

# Use a while loop to iterate and calculate the product of even numbers
while counter <= N:
    product_total *= counter  # Multiply the current value of counter to product_total
    counter += 2  # Increment the counter by 2 to get the next even number

# Print the total product
print(f"The product of all even numbers up to {N} is {product_total}.")

--------------------------------------------------------------

Product of all Digits
# Prompt the user to enter a number and store it in num
num = int(input())

# Initialize a variable to keep track of the product
product_total = 1

# Use a while loop to iterate and calculate the product of the digits
while num > 0:
    digit = num % 10  # Get the last digit
    product_total *= digit  # Multiply the current digit to product_total
    num = num // 10  # Remove the last digit from num

# Print the total product
print(f"The product of all digits is {product_total}.")

-------------------------------------------------------

Largest Digit in a Number

# Prompt the user to enter a number and store it in num
num = int(input())

# Initialize a variable to keep track of the largest digit
largest_digit = 0

# Use a while loop to iterate and find the largest digit
while num > 0:
    digit = num % 10  # Get the last digit
    if digit > largest_digit:
        largest_digit = digit  # Update largest_digit if current digit is greater
    num = num // 10  # Remove the last digit from num

# Print the largest digit
print(f"The largest digit is {largest_digit}.")

--------------------------------------------------------

Last Even Digit in a Number
# Prompt the user to enter a number and store it in num
num = int(input())
k = num

# Initialize a variable to keep track of whether an even digit is found
found_even = False

# Use a while loop to iterate through each digit to find the first even digit
while num > 0:
    digit = num % 10  # Get the last digit
    if digit % 2 == 0:  # Check if the digit is even
        print(f"The last even digit in {k} is {digit}.")
        found_even = True
        break  # Exit the loop once an even digit is found
    num = num // 10  # Remove the last digit from num

# If no even digit was found, print a message
if not found_even:
    print("No even digit found.")

-------------------------------------------------------

Sum of all non zero digits
# Prompt the user to enter a number and store it in num
num = int(input())
k = num
# Initialize a variable to store the sum of non-zero digits
sum_digits = 0

# Use a while loop to iterate through each digit
while num > 0:
    digit = num % 10  # Get the last digit
    if digit == 0:  # Check if the digit is zero
        num = num // 10  # Remove the last digit from num
        continue  # Skip the rest of the loop for zero digits
    # Add the non-zero digit to the sum
    sum_digits += digit
    num = num // 10  # Remove the last digit from num

# Print the total sum of non-zero digits
print(f"The sum of non-zero digits in {k} is:", sum_digits)

------------------------------------------------------------------

Rectangle Pattern
# Prompt the user to enter the number of rows and store it in rows
rows = int(input())

# Prompt the user to enter the number of columns and store it in columns
columns = int(input())

# Use nested loops to print the rectangle pattern
for i in range(rows):
    for j in range(columns):
        print('*', end='')
    print()  # Move to the next line after printing all columns

----------------------------------------------------------------
Right angled triangle pattern
# Prompt the user to enter the number of rows and store it in rows
rows = int(input())

# Use nested loops to print the right-angled triangle pattern
for i in range(1, rows + 1):
    for j in range(i):
        print('*', end='')
    print()  # Move to the next line after printing each row

---------------------------------------------------------------
Hollow Rectangle Pattern
# Prompt the user to enter the number of rows and store it in rows
rows = int(input())

# Prompt the user to enter the number of columns and store it in columns
columns = int(input())

# Use nested loops to print the hollow rectangle pattern
for i in range(rows):
    if i == 0 or i == rows - 1:
        # Print the top or bottom border of the rectangle
        print('*' * columns)
    else:
        # Print the middle rows with spaces in between
        print('*' + ' ' * (columns - 2) + '*')

--------------

rows = 4
cols = 5

for i in range(1, rows + 1):
    for j in range(cols):
        # Top row OR bottom row OR first column OR last column
        if i == 1 or i == rows or j == 0 or j == cols - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

------------------------------------------------------------------
Pyramid Alphabet Pattern
# Prompt the user to enter the number of rows and store it in rows
rows = int(input())

# Use nested loops to print the pyramid alphabet pattern
for i in range(rows):
    # Print leading spaces
    print(' ' * (rows - i - 1), end='')
    # Print increasing sequence of alphabets
    for j in range(i + 1):
        print(chr(65 + j), end='')
    # Print decreasing sequence of alphabets
    for j in range(i - 1, -1, -1):
        print(chr(65 + j), end='')
    # Move to the next line
    print()

-----------------------------------------------------------



'''

