# Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.
numbers = (10, 20, 30)
print("Original tuple:", numbers)
try:
    numbers[0] = 100
except TypeError:
    print("Tuple is immutable and cannot be changed.")
modified = (100,) + numbers[1:]
print("Modified tuple:", modified)
