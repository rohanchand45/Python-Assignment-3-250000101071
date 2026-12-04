# Write a program to count the number of even and odd elements in a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = sum(1 for n in numbers if n % 2 == 0)
odd = sum(1 for n in numbers if n % 2 != 0)
print("Even:", even)
print("Odd:", odd)
