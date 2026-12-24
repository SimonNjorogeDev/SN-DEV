# Python is an object oriented programming language allowing you to structure your code using classes and objects .
# The DRY principle (Don't Repeat Yourself) means you should avoid writing the same code more than once. Move repeated code into functions or classes and reuse it
# A class is a blueprint for creating objects. An Object on the other hand is an instance of a class
# To create a class, use the keyword class and if fo some reason you have a class definition withno content, put the pass statement to avoid using error

class Student: # class definition
    def __init__(self, name, age): # __init__ is a special method that python runs when you create an object. 
        self.name = name # Self refers to the particular object being created
        self.age = age

student1 = Student("Hassan Njoroge", 23) # creating an object using Student class
print(f"Student_name: {student1.name}" )
print(f"Student_age: {student1.age}")

student2 = Student("Amina Mohammed", 21) # creating another object using Student class
print(f"\nStudent_name: {student2.name}" )
print(f"Student_age: {student2.age}")


# A Simple attempt to model a dog
class Dog:
    def __init__(self, name, age):
        """Initialize name and age attributes"""
        self.name = name
        self.age = age

    def sit(self):
        """Simulate a dog sitting in response to a command"""
        print(f"\n{self.name} is now siting.")

    def roll_over(self):
        """Simulate a dog rolling over in response to a command"""
        print(f"\n{self.name} rolled over")

my_dog = Dog("Bob", 4) # Creating an instance from the class Dog and store the instance in variable my_dog
print(f"\nMy dog's name is {my_dog.name}.")
print(f"My dog is {my_dog.age} years old.")

your_dog = Dog("Winnie", 3) # Creating another instance 
print(f"\nYour dog's name is {your_dog.name}.")
print(f"Your dog is {your_dog.age} years old.")

# Calling methods defined in class Dog: We use the dot notation to call the methods
my_dog.sit()
my_dog.roll_over()

your_dog.sit()
your_dog.roll_over()


# A class restaurant.
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine = cuisine_type

    def describe_restaurant(self):
        print(f"\nWelcome to {self.restaurant_name}.")
        print(f"We have the following cuisines in our menu {self.cuisine}")


restaurant1 = Restaurant("Sarova Hotel",["Italian","French","Thai"])
restaurant1.describe_restaurant()

restaurant2 = Restaurant("Bella Tarova", ["Persian","Italian","Indian"])
restaurant2.describe_restaurant()


