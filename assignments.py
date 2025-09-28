# Integer (int)
x = 10
y = -25

# Float
a = 3.14
b = -0.75

# String (str)
name = "Python"
greet = 'Hello'

# Boolean (bool)
is_valid = True
is_logged_in = False

# List
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4]

# Tuple
point = (3, 4)
colors = ("red", "green", "blue")

# Set
s1 = {1, 2, 3}
s2 = {"apple", "banana", "apple"}  # duplicates removed

# Dictionary (dict)
person = {"name": "Alice", "age": 25}
scores = {"math": 90, "english": 85}

# Print values with their types
all_vars = [x, y, a, b, name, greet,
            is_valid, is_logged_in,
            fruits, numbers, point, colors,
            s1, s2, person, scores]

for var in all_vars:
    print(var, "->", type(var))
