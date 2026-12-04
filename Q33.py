# Write a program to delete an element from a list using the remove() method.
numbers = [10, 20, 30, 40, 50]
element = int(input("Enter element to remove: "))
if element in numbers:
    numbers.remove(element)
print(numbers)
