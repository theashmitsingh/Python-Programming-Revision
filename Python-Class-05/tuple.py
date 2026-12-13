# Tuple - Immutable

nums = (10, 20, 30, 40, 40, 40, 50, 50, 50, 50)
nums2 = 10, 20, 30, 40, 40, 40, 50, 50, 50, 50  # Without parentheses also considered as tuple

print(nums, type(nums))

print(nums[2])

# Count the occurrence
print(nums.count(50))

# Find the value
print(nums.index(20))