# Write a program to insert an element at a specified position in a list.
numbers = [10, 20, 30, 40]
element = int(input("Enter element: "))
position = int(input("Enter index: "))
numbers.insert(position, element)
print(numbers)
