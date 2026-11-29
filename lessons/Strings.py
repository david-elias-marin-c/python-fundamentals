# This is a script demonstrating the use of quotes in Python for defining strings and avoiding conflicts.
print("We can use different 'types' of quotes to avoid conflict in strings")
print('We cannot use "types" of quotes interchangeably, but we can use them to avoid conflict in strings')

# For example, if we want to include an apostrophe in a string, we can use double quotes to define the string
englishWord = "I'm"
print(englishWord) # Output: I'm

# If we want to include double quotes in a string, we can use single quotes to define the string
englishPhrase = 'She said, "Hello!"'
print(englishPhrase) # Output: She said, "Hello!"

# Now, if we want to include both single and double quotes in a string, we can use triple quotes to define the string
englishSentence = """She said, "I'm here!" """  
print(englishSentence) # Output: She said, "I'm here!"

# The triple quotes also allow us to create multi-line strings, which can be useful for longer texts or when we want to preserve the formatting of the string.
multiLineString = """This
is
a
multi-line
string."""
print(multiLineString)
# Output:
# This
# is
# a
# multi-line
# string.

# Len() is a function that returns the number of characters in a string, including spaces and punctuation.
print(len(englishWord)) # Output: 3
print(len(englishPhrase)) # Output: 18
print(len(englishSentence)) # Output: 22 (the trailing space inside the triple quotes counts)

# With in, we can check if a substring exists within a string. It returns True if the substring is found, and False otherwise.
print("Hello" in englishPhrase) # Output: True
print("Hi" in englishPhrase) # Output: False

# This is case sensitive, so we can use the lower() method to convert the string to lowercase before checking for the substring.
print("hello" in englishPhrase) # Output: False
print("hi" in englishPhrase) # Output: False

# With not in, we can check if a substring does not exist within a string. It returns True if the substring is not found, and False otherwise.
# Please be careful, because the results can be confusing understanding the logic of not in, especially when the substring is found in the string. 
# Always remember that not in returns True if the substring is not found, and False if it is found.
print("Hello" not in englishPhrase) # Output: False
print("Hi" not in englishPhrase) # Output: True

# We can manipulate the case using the upper() and lower() methods.
print(englishWord.upper()) # Output: I'M
print(englishPhrase.lower()) # Output: she said, "hello!"

spacesString = "   Hello, World!   "
print(spacesString.strip()) # Output: Hello, World! The strip() method removes any leading and trailing whitespace from the string.