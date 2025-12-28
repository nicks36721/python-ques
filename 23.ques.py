# Q23. Find second largest number in a list?

lst = [5, 8, 1, 4, 9]
lst = list(set(lst))  # remove duplicates
lst.sort()
print("Second largest:", lst[-2])