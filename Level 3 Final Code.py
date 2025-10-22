# Import the random module for a little extra flair
from random import choice

# --- FUNCTIONS ---
# A function to greet the user and check their hobby
def check_hobby(name, hobby):
    # A set of popular hobbies
    # Sets are great for checking if an item exists quickly (hobby in popular_hobbies)
    popular_hobbies = {"reading", "gaming", "hiking", "cooking", "music", "art"}
    
    print("\nHello, " + name + "!")
    
    # Use a conditional statement to check if the hobby is in the set
    if hobby in popular_hobbies:
        print("That's a popular hobby! You have great taste.")
    else:
        print("That's a unique hobby, I like it!")

# --- DATA STRUCTURES ---
# A dictionary to store friends. Dictionaries use key:value pairs.
friends_dict = {}

# A tuple with a secret code. Tuples are unchangeable.
secret_code = (1, 6, 8, 3, 4, 9)

# --- USER INPUT AND LOGIC ---
# Get user input and store it in variables
user_name = input("What is your name? ")
user_hobby = input("What is your favorite hobby? ")

# Call the function with the user's name and hobby
check_hobby(user_name, user_hobby.lower())

# A list to collect friends' names temporarily. Lists are ordered and changeable.
friends_list = []
# Import the random module for a little extra flair
from random import choice

# --- FUNCTIONS ---
# A function to greet the user and check their hobby
def check_hobby(name, hobby):
    # A set of popular hobbies
    # Sets are great for checking if an item exists quickly (hobby in popular_hobbies)
    popular_hobbies = {"reading", "gaming", "hiking", "cooking", "music", "art"}
    
    print("\nHello, " + name + "!")
    
    # Use a conditional statement to check if the hobby is in the set
    if hobby in popular_hobbies:
        print("That's a popular hobby! You have great taste.")
    else:
        print("That's a unique hobby, I like it!")

# --- DATA STRUCTURES ---
# A dictionary to store friends. Dictionaries use key:value pairs.
friends_dict = {}

# A tuple with a secret code. Tuples are unchangeable.
secret_code = (1, 6, 8, 3, 4, 9)

# --- USER INPUT AND LOGIC ---
# Get user input and store it in variables
user_name = input("What is your name? ")
user_hobby = input("What is your favorite hobby? ")

# Call the function with the user's name and hobby
check_hobby(user_name, user_hobby.lower())

# A list to collect friends' names temporarily. Lists are ordered and changeable.
friends_list = []
