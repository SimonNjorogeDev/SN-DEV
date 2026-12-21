# Dictionary is a mutable collection of key-value pairs.
# Unlike indexes for lists, indexes for dictionaries can use many different data types, not just intergers
# The dictionary indexes are called keys and their associated value.
# in python, dictionries are created using curly braces {key1:value,key2:value}

my_cat = {"size":"fat","color":"gray","gender":"female","age":3}

# accesing values using their keys
# trying to acces a key that does not exist in a dctionary will result in a keyError message. 
print("My cat is " + my_cat["size"])
print("My cat is " + my_cat["gender"])
print("=========================")

# starting with an empty dictionary 
alien_0 = {}
print(alien_0) 

# adding items in the dictionary using the key0value pair
alien_0["x-position"] = 0
alien_0["y-position"] = 10
print(alien_0)
alien_0["color"] = "green"
alien_0["points"] = 5
print(alien_0)

# Modifying values in a dictionary
print(alien_0) # output :{'x-position': 0, 'y-position': 10, 'color': 'green', 'points': 5}
alien_0["color"] = "yellow" # chnaging the value of color to yellow
print(alien_0) # output: {'x-position': 0, 'y-position': 10, 'color': 'yellow', 'points': 5}

# Deleting key-value pairs:
# Be awre that the deleted key0value pair is removed permanently.
print(alien_0) #output: {'x-position': 0, 'y-position': 10, 'color': 'yellow', 'points': 5}
del alien_0["points"] # deleting point key + its value
print(alien_0) # output: {'x-position': 0, 'y-position': 10, 'color': 'yellow'}

# Using get() to access values
# When accessing an element in adictionary using a key and the key doesn't exist, you will get an error.
# You can use get() method to  set adefault value that will be returned if the requested  key does not exist
# get method requires a key as the first argument. As a second optional argument, you can pass the value to be returned if the key doesn't exist

student_details = {"name":"Alice","age": 22,"course":"BSc Information Technology","programming_language":"Python"}
university_value = student_details.get("university", "The key does not exist!")
print("\n",university_value)

# Looping through a Dictionary
# 1. Looping through all key-value pairs
# To write a loop for a dictionary, you create names for two variables that will hold the key and value in each key-value pair

for key, value in student_details.items():
    print(f"\nKey: {key}")
    print(f"\nValue: {value}")

# 2. Looping though all the keys in a Dictionary
students = {"Jane":"Python","Mark":"Javascript","Albert":"C++","Gilbert":"Python"}
for name in students.keys(): # this for loop tells python to pull all the keys form the dictionary students and assign them one at a time to the variable name
    print(name.title())

# 3. Looping through all values in a Dictioanry
# The for loop below pull each value from the dictionary and assgins it to the varaibale language
#  We get a list of all chosen languages
print("The following languages were mentioned:")
for language in students.values():
    print(language.title())

# The above approach pull values without checking for repeats.
# For large numbers, it would result in a very repetitive list.
# To see each language choosen without repetition, we can use a set which is a collection of unique items
print("The following languages were mentioned:")
for language in set(students.values()):
    print(language.title()) # Returns a non-repetitve list of languages


# Nesting in Dictionaries
# 1. A list of dictionaries
alien_0 = {"color":"yellow","points":5}
alien_1 = {"color":"green","points":10}
alien_2 = {"color":"red","points":15}

# store the dictionaries in a list
aliens = [alien_0, alien_1, alien_2]

# looping through the list 
for alien in aliens:
    print(alien)

# 2. A list inside a dictionary
# store inforamtion about pizzza being ordered
pizza = {
    "crust": "thick",
    "toppings": ["mushrooms","extra cheese"]
}

print(f"You ordered a {pizza["crust"]}- crust pizza with the following toppings:")
for topping in pizza["toppings"]:
    print(f"\t{topping}")

print("===========================")

# 3. A dictionary inside another dictionary
# You can nest aa dictionary inside another dictionary, but your code can get complicated quickly when you do.
users = {
    "aeinstein": {
        "first": "albert",
        "last": "einstein",
        "location": "princeton"
    },

    "mcurie" : {
        "first": "marie",
        "last": "curie",
        "location": "paris"
    }
}

for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info["first"]} {user_info["last"]}"
    location = user_info["location"]

    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")