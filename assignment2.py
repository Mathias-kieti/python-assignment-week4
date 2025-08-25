# File Read & Write Challenge
try:
    # Read original file
    with open("input.txt", "r") as infile:
        content = infile.read()

    # Modify content (example: convert to uppercase)
    modified_content = content.upper()

    # Write to a new file
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("File modified and written to output.txt successfully!")

except FileNotFoundError:
    print("The input file does not exist!")
except Exception as e:
    print(f"An error occurred: {e}")
