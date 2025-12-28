# Q12: Check if a string is a palindrome ?

s = input("Enter a string: ")
print("Palindrome" if s == s[::-1] else "Not palindrome")