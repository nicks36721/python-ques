# Q13: Count vowels in a string ?

s = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = sum(1 for char in s if char in vowels)
print("Vowels:", count)