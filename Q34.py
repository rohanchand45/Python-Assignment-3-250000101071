# Write a program to delete an element from a specified index using pop().
numbers = [10, 20, 30, 40, 50]
index = int(input("Enter index to remove: "))
if -len(numbers) <= index < len(numbers):
    print("Removed:", numbers.pop(index))
    print(numbers)
else:
    print("Invalid index")
