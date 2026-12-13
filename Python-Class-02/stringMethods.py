name = "Tony Stark"

# String operations

# Strings in python are immutable

print(name.upper()) # Creates a new string
print(name) # Does not change the original string
print(name.lower())

# Search or find in string

print(name.find("ark")) # Returns the index

# Replace the string

print(name.replace("Tony Stark", "Iron Man")) # Returns the new string
print(name.replace("Stark", "Iron"))
print(name.replace("T", "P"))

# Check for presence

print('S' in name) # Returns the boolean value