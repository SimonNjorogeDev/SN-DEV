# in python when we want to display something on the screen we use print()function
# to display the text or message hello world we write print("Hello World")

print("Hello World")
print("Welcome to the world of python")
print("I am a print() function and my purpose is to display a message or output ")
print("I can also display numbers like 1,2,3,4,5.")

# When naming variables, there are some rules that we need to follow or the naming conventions that we need to follow.
# 1. Variable names can only contain letter, numbers and underrscores
# 2. Variable names cannot start with a number
# 3. Variable names cannot contain spaces
# 4. Variable name cannot be a reserved keyword in python like print, if, else, for, while etc
# 5. Variable names should be descriptive and meaningful eg name, age, height, is_learning_python etc instead of n, a, y.
# 6. Variable names should be in lowercase letters.
# 7. if a variable name contain multiple words, use underscores to separate the words eg is_learning_python.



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

print("================================")
#adding whitespace to your text using \n for new line and \t for tab space
print("python is a programming language\nIt is easy to learn and use\nIt is used for: web development, data science, artificial intelligence, machine learning and many more.")

print("================================")
# To strip whitespace from the beginning and the end of a string we can use the strip() method.
text = "   Hello World   "
print("Original text:", text)
text_stripped = text.strip()
print("Stripped text:", text_stripped)

#double quotes and single quotes in python.
print("This is a string with double quotes")
print('This is a string with single quotes')
print('Albert Einstein once said, "Imagination is more important than knowledge."') #single quotes can be used to enclose a string that contains double quotes
print("Albert Einstein once said, 'Imagination is more important than knowledge.'") #double
