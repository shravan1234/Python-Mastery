word = input("Enter a word: ")
count = 0
index = 0

while index < len(word):
    if word[index] in "aeiou":
        count += 1
    index += 1

print("Vowels:", count)