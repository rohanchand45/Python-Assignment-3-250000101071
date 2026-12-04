# Write a program to find the longest word in a given sentence using string operations.
sentence = input("Enter a sentence: ")
words = sentence.split()
if words:
    print("Longest word:", max(words, key=len))
else:
    print("No words entered.")
