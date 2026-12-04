# Write a program to count the number of digits, alphabets and special characters in a string.
text = input("Enter a string: ")
digits = sum(1 for ch in text if ch.isdigit())
alphabets = sum(1 for ch in text if ch.isalpha())
special = sum(1 for ch in text if not ch.isalnum() and not ch.isspace())
print("Digits:", digits)
print("Alphabets:", alphabets)
print("Special characters:", special)
