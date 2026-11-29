# This program demonstrates multiple variable assignment in Python.
# Using commas, we can assign values to multiple variables in one line.
x,y,z = "Apple", "Banana", "Cherry"
print(x,y,z)

d, e, f = "David", "Edward", "Frank"

# Another way to assign the same value to multiple variables is by using the assignment operator (=) multiple times in one line.
a = b = c = "Orange"
print(a,b,c)

# We can concatenate strings using the + operator. This allows us to combine multiple strings into one.
print("My favorite fruit is " + x)
print(y + " is my second favorite fruit.")


# Also we can concatenate using commas
print(d, "loves", x, "and", y)