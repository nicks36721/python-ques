# Q26. Frequency of each character in a string ?

s = input("Enter a string: ")
freq = {}
for char in s:
    freq[char] = freq.get(char, 0) + 1
print("Frequencies:", freq)