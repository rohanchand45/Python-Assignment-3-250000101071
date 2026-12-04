# Write a program to find the first and last occurrence of a character using string methods.
text = input("Enter a string: ")
ch = input("Enter character: ")
print("First occurrence:", text.find(ch))
print("Last occurrence:", text.rfind(ch))
