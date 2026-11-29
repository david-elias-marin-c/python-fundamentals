# This code demonstrates the use of boolean values in Python. It includes examples of how to assign boolean values to variables, evaluate expressions that result in boolean values, and check the type of variables using the isinstance function.
t = True
f = False
x = 2
y = 3.14

print(t) # Output: True. This is because the variable 't' is assigned the boolean value True.
print(f) # Output: False. This is because the variable 'f' is assigned the boolean value False.

print(5 > 3) # Output: True. This is because the expression 5 > 3 evaluates to True, as 5 is indeed greater than 3.
print(5 < 3) # Output: False. This is because the expression 5 < 3 evaluates to False, as 5 is not less than 3.

print(bool("Hello World")) # Output: True. This is because non-empty strings are considered True in Python.
print(bool("")) # Output: False. This is because an empty string is considered False in Python.
print(bool(0)) # Output: False. This is because the integer 0 is considered False in Python.
print(bool(None)) # Output: False. This is because the value None is considered False in Python.

print(isinstance(x, int)) # Output: True. This is because the variable 'x' is an instance of the int class.
print(isinstance(y, int)) # Output: False. This is because the variable 'y' is not an instance of the int class; it is a float.

# isinstance is a built-in function in Python that checks if an object is an instance of a specified class or a subclass thereof. It returns True if the object is an instance of the class or a subclass, and False otherwise. In this code, we are using isinstance to check if 'x' is an instance of int (which is True) and if 'y' is an instance of int (which is False).