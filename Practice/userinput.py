#Grocery Shopping Planner
# Prompt the user to enter their name and store it in user_name
user_name = input()

# Prompt the user to enter the number of items they plan to purchase and store it in items_count
items_count = int(input())

# Prompt the user to enter their total budget for shopping and store it in total_budget
total_budget = float(input())

# Prompt the user to confirm if they have a discount coupon and store it in has_coupon
has_coupon = input().strip().lower() == 'true'

# Print a summary message that includes all the details collected from the user
print("Grocery Shopping Summary:")
print(f"Name: {user_name}")
print(f"Number of items: {items_count}")
print(f"Total budget: $ {total_budget}")
print(f"Has discount coupon: {has_coupon}")

'''Write a program to take your name as input and print a greeting message.

Take an integer input from the user and print it.

Take a float number as input and print it.

Take two values in a single line from the user and print both of them.

Take three integers in one line and print their sum.

Take a list of space-separated numbers from the user and store them in a list.

Take a single character as input and print it.

Ask the user to enter "True" or "False" and store it as a boolean value.

Take radius as input and calculate the area of a circle.'''

# 1. String input
name = input("Enter your name: ")
print("Hello", name)
print()

# 2. Integer input
num = int(input("Enter a number: "))
print("You entered:", num)
print()

# 3. Float input
price = float(input("Enter the price: "))
print("Price is:", price)
print()

# 4. Two inputs in one line
a, b = input("Enter two values: ").split()
print("a =", a, "b =", b)
print()

# 5. Three integers in one line
x, y, z = map(int, input("Enter three numbers: ").split())
print("Sum =", x + y + z)
print()

# 6. List of numbers
numbers = list(map(int, input("Enter numbers: ").split()))
print("List =", numbers)
print()

# 7. Character input
ch = input("Enter a character: ")[0]
print("You entered:", ch)
print()

# 8. Boolean-like input
val = input("Enter True or False: ")
flag = (val == "True")
print("Flag value =", flag)
print()

# 9. Input + calculation
radius = float(input("Enter radius: "))
area = 3.14 * radius * radius
print("Area =", area)
print()

# 10. Input inside a loop
for i in range(3):
    num_loop = int(input(f"Enter number {i+1}: "))
    print("You entered:", num_loop)
print()

# 11. Sentence to list of words
text = input("Enter a sentence: ")
words = text.split()
print("Words:", words)

#Practice - functions part

# Function to add two numbers
def add(a, b):
    return a + b

# Function to subtract two numbers
def subtract(a, b):
    return a - b

# Function to multiply two numbers
def multiply(a, b):
    return a * b

# Function to divide two numbers
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Undefined (cannot divide by zero)"

# Prompt the user to enter numbers
number1 = float(input())
number2 = float(input())

# Perform operations by calling functions
sum_result = add(number1, number2)
difference_result = subtract(number1, number2)
product_result = multiply(number1, number2)
division_result = divide(number1, number2)

# Display the results exactly like sample output
print(f"Addition of the two numbers: {sum_result}")
print(f"Subtraction of the two numbers: {difference_result}")
print(f"Multiplication of the two numbers: {product_result}")
print(f"Division of the two numbers: {division_result}")

