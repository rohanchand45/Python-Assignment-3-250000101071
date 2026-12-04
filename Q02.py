# Write a program to count the number of vowels in a given string.
text = input("Enter a string: ")
count = sum(1 for ch in text.lower() if ch in "aeiou")
print("Number of vowels:", count)
