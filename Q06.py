# Write a program to count uppercase and lowercase characters in a string.
text = input("Enter a string: ")
upper = sum(1 for ch in text if ch.isupper())
lower = sum(1 for ch in text if ch.islower())
print("Uppercase:", upper)
print("Lowercase:", lower)
