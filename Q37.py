# Write a program to find the second-largest element in a list.
numbers = [12, 45, 23, 67, 45, 89]
unique = sorted(set(numbers))
if len(unique) >= 2:
    print("Second-largest:", unique[-2])
else:
    print("No second-largest distinct element")
