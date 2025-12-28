#  Q39. Sum of digits of a number?

num = 1234
total = sum(int(digit) for digit in str(num))
print("Sum of digits:", total)