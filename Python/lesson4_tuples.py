# Tuples look like list except that you use parentheses instead of square brackets
# Tuples are immutable. 
# Oce you define a tuple, you can access indivivdual elements using each item's index just as you would do fo a list.

# defining a tuple with a rectangle's dimensions
dimensions = (200,50)
print(dimensions[0]) # output 200
print(dimensions[1]) # output 50

# if we try to change the value of the first element we get a => TypeError: 'tuple' object does not support item assignment
#dimensions[0] = 250

# You can also loop through a tuple as you were doing with the lists using for loop:
coordinates = (2.5,4)
for coordinate in coordinates:
    print(coordinate) # output the two values 2.5 and 4 
print("End of the loop")
print("==========================")

# Writing Over a Tuple
# Although you cannot modify a tuple, you can assign a new value to a variable that represents the tuple:
dimensions = (300,100)
print("Original dimensions:")
for dimension in dimensions:
    print(dimension)

# reassign new values to dimensions
dimensions = (100,100)
print("\nModified Dimensions:")
for dimension in dimensions:
    print(dimension)

# Compared to lists, tuples are simple data structures. 
# Use them when you want to store a set of values that should not be change throughout the program
