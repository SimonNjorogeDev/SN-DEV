# in python when we want to display something on the screen we use print()function
# to display the text or message hello world we write print("Hello World")

print("Hello World")
print("Welcome to the world of python")
print("I am a print() function and my purpose is to display a message or output ")

print("I can also display numbers like 1,2,3,4,5.")

name = "Simon"
age = 25
height = 1.75
is_learning_python = True

print("My name is ", name)
print("I am ", age, "years old")
print("My height is ", height, "meters")
print("Am I learning Python? ", is_learning_python)
print("================================")

# printing the type of the variables
print("The type of name is ", type(name))
print("The type of age is ", type(age))
print("The type of height is ", type(height))
print("The type of is_learning_python is ", type(is_learning_python))
print("================================")

# using an f-string we can also display the details of the variables inside a single print statement 
print(f"My name is {name}, I am {age} years old, My height is {height} metres and Am I learning Python? {is_learning_python}")
