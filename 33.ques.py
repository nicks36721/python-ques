#  Q33. Read a file and print contents ?

# Assuming 'data.txt' exists
with open('data.txt', 'r') as file:
    content = file.read()
    print(content)