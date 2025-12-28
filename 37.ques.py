# Q37. Function to return maximum of a list?

def find_max(lst):
    max_val = lst[0]
    for i in lst:
        if i > max_val:
            max_val = i
    return max_val

print(find_max([3, 7, 2, 9, 1]))
