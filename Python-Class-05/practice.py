# Given a list of roll numbers: [101, 105, 102, 101, 108, 105, 110]. Print all unique roll numbers in the list

# Given employee records in the form of a list of tuples where each tuple contains:
# (Employee ID, Employee Name, Salary)

# Example - [
#   (101, Alice, 50000)
#   (102, Bob, 65000)
#   (103, Charlie, 45000)
# ]

# Ask user to enter Employee ID and search it inside records.


# Question 1
print ("Question 1 Solution:")

roll_numbers = [101, 105, 102, 101, 108, 105, 110]

unique_roll_numbers = set(roll_numbers)
print(unique_roll_numbers)

unique_roll_numbers2 = dict.fromkeys(roll_numbers)
print(unique_roll_numbers2)

# Question 2
print("Question 2 Solution:")

employee_details = [(101, "Alice", 50000), (102, "Bob", 65000), (103, "Charlie", 45000)]

employee_id = int (input ("Enter employee id to search: "))

for id, name, salary in employee_details:
    if (id == employee_id):
        print(id, name, salary)
        break