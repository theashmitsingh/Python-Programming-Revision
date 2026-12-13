# List - Mutable

marks = [86, 98, 78, 95, 82]

print(marks, type(marks))

# Length of list
print(len(marks))

# Index
print(marks[2])
print(marks[-1])

# Slicing a list - list [start_index:end_index] -> end_index (optional)
print(marks[0:2])
print(marks[-3:-1])
print(marks[-3:])
print(marks[:2])

# Loops on list

for score in marks:
    print(score)


# Add a value at end list.append(value)
marks.append(50)
print(marks)

# Insert element at a particular index
marks.insert(1, 99)
print(marks)

print(100 in marks)

marks.clear()
print(marks)
print(len(marks))