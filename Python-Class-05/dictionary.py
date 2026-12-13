# Dictionary - collection of key, value pairs (Mutable)
    # Keys - Unique
    # Value - Duplicate (allowed)

marks = {
    "Math": 99,
    "Physics": 97,
    "Chemistry": 98
}

print(marks, type(marks))

marks["Physics"] = 95
marks["English"] = 96
print(marks["Physics"])

print(marks)

for i in marks:
    print(i, marks[i])