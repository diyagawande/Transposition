# Diya Gawande
# 2/3/25

import math


# Encrypts input text
def encryption(plaintext, key):
    ciphertext = [''] * key  # Creates list of empy strings of length key
    for column in range(key):  # Iterate through each column
        index = column  # Assign column value to index to use it in inner while-loop
        while index < len(plaintext):  # Use while loop to fill out each column from top to bottom
            ciphertext[column] += plaintext[index]  # Append character at current index to string and current column
            index += key  # Increment index by value of key
    return ''.join(ciphertext)  # Convert ciphertext list to string


# Decrypts input text
def decryption(ciphertext, key):
    numRows = key  # Set number of rows based on value of key
    numColumns = int(math.ceil(len(ciphertext) / float(key)))  # Set number of columns
    numShadedBoxes = (numRows * numColumns) - len(ciphertext)  # Calculate number of shaded boxes in last column
    plaintext = [''] * numColumns  # Create list of empty string of length number of columns
    column, row = 0, 0

    for char in ciphertext:  # Iterate through each character in ciphertext
        plaintext[column] += char  # Add character to plaintext at current column and row
        column += 1  # Increment column so that next iteration fills in the next column
        # After reaching last column/shaded column, move to the first column of next row
        if column == numColumns or (column == numColumns - 1 and row >= numRows - numShadedBoxes):
            column = 0
            row += 1

    return ''.join(plaintext)  # Convert plaintext list to string


# Main function
def main():
    text = input("Enter text to encrypt or decrypt: ")
    opType = input("Enter 'E' for encryption or 'D' for decryption: ")
    key = int(input("Enter integer for key: "))

    if opType.upper() == 'E':
        result = encryption(text, key)
        print("Encrypted text:", result)
    elif opType.upper() == 'D':
        result = decryption(text, key)
        print("Decrypted text:", result)
    else:
        print("Invalid option. Use 'E' for encryption or 'D' for decryption.")


if __name__ == "__main__":
    main()