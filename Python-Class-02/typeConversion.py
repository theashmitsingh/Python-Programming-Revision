age = input ("Enter the age: ")
print(age, type(age))   # Type: String

new_age = int(age) + 1
print(new_age)

marks = int(input("Enter the marks: ")) # Typecasting to Integer
print("Marks:", marks)

# int(), float(), double(), bool(), str() - In-built functions

print(1 + 2.5) # Type conversion - python does it automatically (Implicit converstion)
print(1 + int(3.14)) # Type casting - done by programmer (Explicit conversion)