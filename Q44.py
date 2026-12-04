# Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.
original = [10, 20, 30]
copied = original.copy()
assigned = original
original.append(40)
print("Original:", original)
print("copy():", copied)
print("Direct assignment:", assigned)
