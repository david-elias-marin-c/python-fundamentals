# String manipulation in Python
# This is a script demonstrating various string manipulation techniques in Python, including indexing, slicing, and using built-in string methods.
phrase = "This is a phrase that we will manipulate"
thisIsAnotherPhrase = "I am bad at Python! Really bad at Python"
finalPhrase = "This text is full of UPPERCASE letters and lowercase letters"

# Indexing allows us to access individual characters in a string using their position.
print(phrase[0])  # Output: T. This is because the character at index 0 is 'T'
print(phrase[4]) # Output: a space. This is because the character at index 4 is a space

# Slicing allows us to extract a portion of the string using the syntax string[start:end]
print(phrase[0:4]) # Output: "This". Because the slice starts at index 0 and ends at index 4

print(len(phrase)) # Output: 40. The length of the string is 40 characters, including spaces.
print(phrase[0:39]) # This is not showing the last character because the slice ends at index 39, which is the last index of the string. The end index is exclusive, meaning it does not include the character at that index.
print(phrase[0:40]) # However, if we specify the end index as 40, it includes the last character because the slice goes up to index 40, which is beyond the last index of the string.
# In summary, the end index in slicing is exclusive, so it does not include the character at that index.


# We can also use negative indexing to access characters from the end of the string.
print(phrase[-1]) # Output: "e". This is because the character at index -1 is 'e', which is the last character of the string.
print(phrase[-5]) # Output: "u". This is because the character at index -5 is 'u', which is the fifth character from the end of the string.

# We can use the replace() method to replace a substring with another substring in the string.
print(thisIsAnotherPhrase.replace("bad", "good")) # Output: "I am good at Python! Really good at Python"

# We can use the split() method to split a string into a list of substrings based on a specified delimiter. By default, the delimiter is a space.
print(thisIsAnotherPhrase.split(" "))

print("uppercase".lower() in finalPhrase.lower())