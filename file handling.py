with open("input.txt", "r") as infile:
    data = infile.read().upper()

with open("output.txt", "w") as outfile:
    outfile.write(data)

print("File processing complete.")
# This code reads the contents of 'input.txt', converts all text to uppercase,
# and writes the result to 'output.txt'.
# It uses context managers to ensure files are properly opened and closed.

filename = input("Enter the filename: ")

try:
    with open(filename, "r") as file:
        print(file.read())
except FileNotFoundError:
    print("Error: File not found.")
except IOError:
    print("Error: Cannot read the file.")
# This code prompts the user for a filename, attempts to open and read the file,
# and handles potential errors such as the file not being found or read issues.