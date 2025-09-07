# Program to read a text file and handle errors

try:
    # Open the file in read mode
    with open("sample.txt", "r") as file:
        # Read and print line by line
        for line in file:
            print(line.strip())   # strip() removes extra newline characters
except FileNotFoundError:
    print("Error: The file 'sample.txt' does not exist.")
