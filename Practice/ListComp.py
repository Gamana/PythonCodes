# Allow the user to enter a list of numbers and store it in numbers_list
input_string = input()
numbers_list = input_string.split()

# Convert the input string into a list of integers
for i in range(len(numbers_list)):
    numbers_list[i] = int(numbers_list[i])

# Calculate the sum of all numbers in the list without using sum()
total_sum = 0
for number in numbers_list:
    total_sum += number

# Calculate the average
average = total_sum / len(numbers_list)

# Print the average of the list
print("The average of the list is:", average)

print("-----------------------------------")

numbers_list = [int(x) for x in input().split()]
average = sum(numbers_list) / len(numbers_list)
print("The average of the list is:", average)

print("-----------------------------------")

# Allow the user to enter a list of numbers and store it in numbers_list
input_string = input()
numbers_list = input_string.split()

# Convert the input string into a list of integers
for i in range(len(numbers_list)):
    numbers_list[i] = int(numbers_list[i])

# Prompt the user to enter start and end indices for the sublist
start_index = int(input())
end_index = int(input())

# Use list slicing to extract and print the sublist
sublist = numbers_list[start_index:end_index]
print("Extracted sublist:", sublist)


print("-----------------------------------")

# Allow the user to enter a list of numbers and store it in numbers_list
input_string = input()
numbers_list = input_string.split()

# Convert the input string into a list of integers
numbers_list = [int(num) for num in numbers_list]

# Use list comprehension to create a list of squares
squares_list = [num ** 2 for num in numbers_list]
print("List of squares:", squares_list)

print("-----------------------------------")

# Allow the user to enter a list of numbers and store it in numbers_list
input_string = input()
numbers_list = input_string.split()

# Convert the input string into a list of integers
for i in range(len(numbers_list)):
    numbers_list[i] = int(numbers_list[i])

# Create a dictionary to count occurrences of each number
occurrences = {}
for number in numbers_list:
    if number in occurrences:
        occurrences[number] += 1
    else:
        occurrences[number] = 1

# Print each unique number along with its count
for number, count in occurrences.items():
    print(f"{number} occurs {count} time(s)")

print("-----------------------------------")

# Allow the user to enter two lists of numbers and store them in numbers_list1 and numbers_list2
input_string1 = input()
input_string2 = input()
numbers_list1 = input_string1.split()
numbers_list2 = input_string2.split()

# Convert the input strings into lists of integers using loops
for i in range(len(numbers_list1)):
    numbers_list1[i] = int(numbers_list1[i])
for i in range(len(numbers_list2)):
    numbers_list2[i] = int(numbers_list2[i])

# Convert the lists into sets to remove duplicates
set1 = set(numbers_list1)
set2 = set(numbers_list2)

# Find the symmetric difference of the two sets
symmetric_diff_set = set1.symmetric_difference(set2)

# Convert the set of symmetric difference elements into a sorted list
symmetric_diff_list = sorted(symmetric_diff_set)

# Print the symmetric difference of elements
print(f"Symmetric difference of elements: {symmetric_diff_list}")

print("-----------------------------------")

# Allow the user to enter two lists of numbers and store them in numbers_list1 and numbers_list2
input_string1 = input()
input_string2 = input()
numbers_list1 = input_string1.split()
numbers_list2 = input_string2.split()

# Convert the input strings into lists of integers using loops
for i in range(len(numbers_list1)):
    numbers_list1[i] = int(numbers_list1[i])
for i in range(len(numbers_list2)):
    numbers_list2[i] = int(numbers_list2[i])

# Convert the lists into sets to remove duplicates
set1 = set(numbers_list1)
set2 = set(numbers_list2)

# Check if set1 is a subset of set2
if set1.issubset(set2):
    print("Set 1 is a subset of Set 2.")
else:
    print("Set 1 is not a subset of Set 2.")

print("-----------------------------------")

# Prompt the user to enter a sentence and store it in a variable called sentence
sentence = input()

# Split the sentence into words
words = sentence.split()

# Create an empty dictionary to store word counts
word_count = {}

# Count the occurrences of each word
for word in words:
    word = word.strip(".,!?;:")
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# Print each word along with its count
for word, count in word_count.items():
    print(f"{word}: {count}")

print("-----------------------------------")




