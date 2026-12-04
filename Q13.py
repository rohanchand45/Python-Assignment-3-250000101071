# Write a program to check whether a given string starts and ends with a particular character.
text = input("Enter a string: ")
ch = input("Enter character: ")
print("Starts and ends with character:", text.startswith(ch) and text.endswith(ch))
