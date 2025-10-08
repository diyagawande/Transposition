# Diya Gawande
# 2/12/25

import math

# Define uppercase letters and allowed characters (including space, tab, and newline)
UPPERLETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LETTERS_AND_SPACE = UPPERLETTERS + UPPERLETTERS.lower() + " \t\n"


def removeNonLetters(message):
    lettersOnly = [] # initialize empty list/array to hold the message with non-letters removed
    for char in message: # loop through each character (char) in message
        if char in LETTERS_AND_SPACE: # append char to list/array if it is in LETTERS_AND_SPACE constant
            lettersOnly.append(char)
    return ''.join(lettersOnly) # convert list/array to string and return result

def loadDictionary():
    dictionaryFile = open('dictionary.txt') # load dictionary.txt
    englishWords = {} # instantiate empty object
    # set value for each word in empty object to None value (don't need the value just the words/keys)
    # rationale for using object vs list: faster to find ea word using objects vs lists
    for word in dictionaryFile.read().split('\n'):
        englishWords[word] = None
    dictionaryFile.close()
    return englishWords

ENGLISH_WORDS = loadDictionary() # call loadDictionary() function and store results in ENGLISH_WORDS constant


# returns ratio (float value of 0.0 to 1.0) of english words to total words in message
def getEnglishCount(message):
    message = message.upper() # use .upper() method to convert all letters in message to upper case
    message = removeNonLetters(message) # use removeNonLetters() function to remove non-letters from message
    possibleWords = message.split() # use .split() method to convert message to an array/list and
    # store in variable possibleWords
    if possibleWords == []: # if message has no english words return 0.0
        return 0.0 # (otherwise would get a divide-by-zero error)
    matches = 0 # initialize matches variable to 0
    for word in possibleWords: # loop/iterate through all words in possibleWords list/array
        if word in ENGLISH_WORDS: # increment matches variable if word is in the ENGLISH_WORDS constant
            matches += 1
    return float(matches) / len(possibleWords) # calculate and return ratio of English words to total words in message

# function returns true if message contains specified or default parameters for percentage of words (in dictionary file)
# and percentage of letters deemed to be proper English
def isEnglish(message, wordPercentage=20, letterPercentage=85): # provide default values for wordPercentage & letterPercentage
    # determine whether percentage of words from message that are in the dictionary file meets the parameter wordPercentage
    wordsMatch = getEnglishCount(message) * 100 >= wordPercentage
    # get number of letters in message after removing non-letter chars
    numLetters = len(removeNonLetters(message))
    # calculate percentage of letters within message
    messageLettersPercentage = float(numLetters) / len(message) * 100
    # determine whether percentage of letters in message meets the parameter letterPercentage
    lettersMatch = messageLettersPercentage >= letterPercentage
    # return true if word percentage and letter percentage meet criteria passed as parameters to the function
    return wordsMatch and lettersMatch

# Function to remove non-letter characters from a message
def remove_non_letters(message):
    return ''.join([char for char in message if char in LETTERS_AND_SPACE])


# Function to decrypt a transposition cipher
def transposition_decrypt(ciphertext, key):
    num_columns = math.ceil(len(ciphertext) / key)  # Calculate number of columns in the transposition grid
    num_rows = key  # Rows correspond to the key
    num_shaded_boxes = (num_columns * num_rows) - len(ciphertext)  # Calculate shaded boxes in the last column
    plaintext = [''] * num_columns  # Create a list of strings for decrypted message
    col, row = 0, 0  # Initialize grid position
    for symbol in ciphertext:
        plaintext[col] += symbol  # Append character to appropriate column
        col += 1  # Move to next column
        # Move to the next row when reaching the last column or shaded area
        if (col == num_columns) or (col == num_columns - 1 and row >= num_rows - num_shaded_boxes):
            col = 0
            row += 1
    return ''.join(plaintext)  # Join decrypted columns into a single string


# Function to perform brute-force attack on a transposition cipher
def transposition_hacker():
    ciphertext = input("Enter ciphertext to hack: ")  # Prompt user for ciphertext
    for key in range(1, len(ciphertext)):  # Try every possible key
        decrypted_text = transposition_decrypt(ciphertext, key)  # Decrypt using the current key
        if isEnglish(decrypted_text):
            print(f'Key {key}: {decrypted_text}')  # Output decrypted text with key


# Run the transposition hacker when the script is executed directly
if __name__ == "__main__":
    transposition_hacker()
