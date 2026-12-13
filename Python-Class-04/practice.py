# Print all odd numbers from 1 to 20

# Print the table of 57

# Print all multiples of 3 from 1 to 50 but skip 15

# Take 2 integers a and b as input.
# Find and print the first number between 1 and 1000 that is divisible by both numbers

# Question 1
print("Print all odd numbers from 1 to 20")
for i in range(1, 21, 2):
    print (i)


# Question 2
print("Table of 57")
for i in range (1, 11):
    print (57 * i)


# Question 3
print("Print all multiples of 3 from 1 to 50 but skip 15")

for i in range (1, 51):
    if (i == 15):
        continue
    elif (i % 3 == 0):
        print(i)

# Question 4
print("Question 4")
a = int (input ("Enter first number: "))
b = int (input ("Enter second number: "))

for i in range (1, 1001):
    if (i % a == 0 and i % b == 0):
        print(i)
        break

