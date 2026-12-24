# The Car Class which we will be using 
class Car:
    def __init__(self, make, model, year):
        """Initialize the attributes to describe a car"""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0 # default value

    def describe_car(self):
        """Return a neatly formatted descriptive name"""
        full_name = f"{self.year} {self.make} {self.model}"
        return full_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage"""
        print(f"This car has {self.odometer_reading} km on it.")

    def update_odometer(self, mileage):
        """Modifying an Attribute's value through a method"""
        self.odometer_reading = mileage

    def increment_odometer(self,km):
        "Add the givren amount to the odometer reading."
        self.odometer_reading += km

my_new_car = Car("Toyota","landcrusier j250", 2024)
print(f"I bought a {my_new_car.describe_car()}.")
my_new_car.read_odometer()# Default value: This car has 0 km on it.

# Modifying an attribute's value directly through an instance.
# We use the dot notation to access the car's odometer reading and set its value directly
my_new_car.odometer_reading = 23000
my_new_car.read_odometer() # This car has 23000 km on it.

#Modifying an attiribute's value through a method
my_new_car.update_odometer(15000)
my_new_car.read_odometer() #This car has 15000 km on it.

# Incrementing an Attibute'snvalue through a method
my_used_car = Car("subaru","outback",2019)
print(f"\nI have a {my_used_car.describe_car()}.")

my_used_car.update_odometer(60000)
my_used_car.read_odometer() # This car has 60000 km on it.

my_used_car.increment_odometer(100)
my_used_car.read_odometer() #This car has 60100 km on it


# Inheritance: Inheritance allows a class (child class) to acquire the attributes and methods of the first class (parent class)
# The child class can inherit any or all the attributes and methods of its parent class, but it is also free to define its own.

class ElectricCar(Car): #Send the parent class as parameter inside the child class
    """Represents aspects of a car, specific to electric vehicles"""
    def __init__(self, make, model, year):
        "Initialize attributesof the parent class."
        super().__init__(make, model, year)
        self.battery_size = 60 # added battery_size attribute which is unique. It is not there in the parent class

    def describe_battery(self):
        """Print a statement describing the attery size"""
        print(f"This car has a {self.battery_size}-kWh battery.")

    def fill_gas_tank(self):
        """Electric cars don't have gas tanks"""
        print("This car does not have a gas tank.")

my_tesla = ElectricCar("tesla","model 3", 2024)
print(f"\nI bought a {my_tesla.describe_car()}")
my_tesla.describe_battery()


# Method Overriding: When you define a method in child class with the same name in the parent class
# Say  class car had a method called fill_gas_tank(). This method is meanignless for an all-electric vehicle, so yo might want to override this method.
my_tesla.fill_gas_tank() # Python will ingonre the  method fill_gas_tank in Car and run its own version of the fill_gas_tank method

# Composition in Classes: It allows you to break large class into smaller classes that work together
# Say a student calss collecting address details
class student:
    def __init__(self,name, street, city, postal_code):
        self.name = name
        self.street = street
        self.city = city
        self.postal_code = postal_code

    def format_address(self):
        return f"{self.street}, {self.city}, {self.postal_code}"

# The address is clearly its own idea, so it can become its own class

class Address:
    def __init__(self,street, city, postal_code):
        self.street = street
        self.city = city
        self.postal_code = postal_code

    def format(self):
        return f"{self.street}, {self.city}, {self.postal_code}"


class Student:
    def __init__(self, name, address):
        self.name = name
        self.address = address # Student HAS AN Address

home = Address("Mumbi", "Murang'a", 10200)
student = Student("Amina", home)
print(student.address.format())
