# Step 1: Take user input and write to a file
user_input = input("Enter some text: ")
with open("output.txt", "w") as file:   # "w" = write mode (overwrites file if exists)
    file.write(user_input + "\n")

# Step 2: Append additional data
extra_input = input("Enter additional text to append: ")
with open("output.txt", "a") as file:   # "a" = append mode
    file.write(extra_input + "\n")

# Step 3: Read and display final content
print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:   # "r" = read mode
    for line in file:
        print(line.strip())
