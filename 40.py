# Q40. Find all occurrences of a word in a file?

word = input("Enter word to search: ")

with open('data.txt', 'r') as file:
    content = file.read()
    occurrences = content.lower().count(word.lower())
    print(f"'{word}' found {occurrences} times.")