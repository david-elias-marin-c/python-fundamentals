# In Python, there are several numeric data types, including integers, floats, and complex numbers. We can convert between these types using built-in functions.
x = 1
y = 2.5
z = 3j

# We can use the type() function to check the data type of a variable

print(type(x)) # Output: <class 'int'>
print(type(y)) # Output: <class 'float'> # In Spanish, we call this "Número decimal"
print(type(z)) # Output: <class 'complex'> # In Spanish, we call this "Número imaginario"

# We can convert to Float using the float() function
xFloat = float(x) # Convert integer to float
print(type(xFloat)) # Output: <class 'float'>
print(xFloat) # Output: 1.0

# We can convert to Integer using the int() function
yInteger = int(y) # Convert float to integer
print(type(yInteger)) # Output: <class 'int'>
print(yInteger) # Output: 2 This is because truncation occurs when converting a float to an integer, meaning the decimal part is discarded.

# We can convert to Complex using the complex() function
xComplex = complex(x) # Convert integer to complex
print(type(xComplex)) # Output: <class 'complex'>
print(xComplex) # Output: (1+0j)

yComplex = complex(y) # Convert float to complex
print(type(yComplex)) # Output: <class 'complex'>
print(yComplex) # Output: (2.5+0j)



# Random number generation in Python
# We can use the random module to generate random numbers in Python

import random
print(random.randrange(1, 10)) # Output: A random integer between 1 and 9 (inclusive), not including 10 because the upper bound is exclusive.