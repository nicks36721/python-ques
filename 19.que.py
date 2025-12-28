# Q19. Print all even numbers in a list ?

lst = [2, 5, 8, 9, 12, 17]
evens = [x for x in lst if x % 2 == 0]
print("Even numbers:", evens)