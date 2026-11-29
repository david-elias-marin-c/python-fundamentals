# String data types in Python
# In Python, strings can be defined using single quotes, double quotes, or triple quotes

singleQuotation = 'This is a single quoted string.'
doubleQuotation = "This is a double quoted string."
tripleSingleQuotation = '''This is a triple single quoted string.'''

print(singleQuotation)
print(doubleQuotation)
print(tripleSingleQuotation)

# Numeric data types in Python
# Python has several numeric data types, including int, float, and complex

integerNumber = 42
floatingPointNumber = 3.14 # In Spanish, we call this "Número decimal"
complexNumber = 2 + 3j # In Spanish, we call this "Número imaginario"

print(integerNumber)
print(floatingPointNumber)
print(complexNumber)

# List data type in Python
# A list is a collection of items that can be of different types
# Lists are mutable, meaning they can be changed after they are created

myList = [0, 1, 2, 3, 4, 5] # Each position in the list is called an "index" and starts at 0.
print(myList)

# Tuple data type in Python
# A tuple is similar to a list but is immutable, meaning it cannot be changed after it is created

myTuple = (0, 1, 2, 3, 4, 5)
print(myTuple)

# Dictionary data type in Python
# A dictionary is a collection of key-value pairs. Each key is unique and maps to a value.
# Dictionaries are mutable, meaning they can be changed after they are created
# Using the indexing operator [] we can access the value associated with a specific key in the dictionary

myDictionary = {
    'name': 'Alice',
    'age': 30,
    'city': 'New York'
}

print(myDictionary)

# Set data type in Python
# A set is a collection of unique items. Sets are unordered and mutable
# But they do not allow duplicate elements. Sets are useful for storing unique values and performing set operations like union, intersection, and difference.

mySet = {1, 2, 3, 4, 5} # Output will be {1, 2, 3, 4, 5} because there are no duplicate elements in the set
mySecondSet = {4, 4, 6, 6, 8} # Output will be {4, 6, 8} (in any order, since sets are unordered) because sets do not allow duplicate elements

print(mySet)
print(mySecondSet)

# Boolean data type in Python
# A boolean data type can have one of two values: True or False.

isPythonFun = True
isPythonBoring = False

print(isPythonFun)
print(isPythonBoring)