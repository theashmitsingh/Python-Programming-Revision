# Write a function to check if a number is odd or even

# Write a function to count the number of vowels in a string

# Write a function to print if a number is prime or not

# Write a function to return the average marks if a list of marks is passed as parameter


# Question 1
print ("Question 1 Solution: ")

num = int (input ("Enter the number: "))

if (num % 2 == 0):
    print ("Even Number")
else :
    print("Odd Number")


# Question 2
print ("Question 2 Solution: ")

str = input ("Enter the word: ")
count = 0

for s in str:
    if (s == 'a' or s == 'e' or s == 'i' or s == 'o' or s == 'u' or s == 'A' or s == 'E' or s == 'I' or s == 'O' or s == 'U'):
        count = count + 1

print ("Number of vowels in string:", count)


# Question 3
print ("Question 3 Solution: ")

num = int(input("Enter a number: "))

is_prime = True

if num <= 1:
    is_prime = False
else:
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

if is_prime:
    print("Prime Number")
else:
    print("Not a Prime Number")


# Question 4
print ("Question 4 Solution: ")

marks = [80, 90, 87, 95, 92]

def avg_marks (marks):
    total = sum(marks)
    avg = total / len(marks)
    print("Average Marks:", avg)

avg_marks(marks)
