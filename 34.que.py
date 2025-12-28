# Q34. Write user input into a file?

data = input("Enter text to save in file: ")
with open('output.txt', 'w') as file:
    file.write(data)