# Write a program to count vowels and consonants separately in a string.
text = input("Enter a string: ")
vowels = sum(1 for ch in text.lower() if ch in "aeiou")
consonants = sum(1 for ch in text.lower() if ch.isalpha() and ch not in "aeiou")
print("Vowels:", vowels)
print("Consonants:", consonants)
