# Import the turtle and random modules
from turtle import *
from random import randint

# 1. Ask for user input and store it in a variable
name = input("Hello there! What's your name? ")

# 2. Print a personalized greeting
print("Nice to meet you, " + name + "!")

# 3. Use the random module and a variable
# Generate a random number between 1 and 10 and store it
random_number = randint(1, 10)
print("I'm thinking of a number between 1 and 10. You got " + str(random_number) + ".")

# 4. Use a conditional statement
if random_number >= 5:
    print("That's a high number! Let's draw a square.")
else:
    print("That's a low number. Let's draw a triangle.")

# 5. Use the turtle module and a loop to draw a shape
if random_number >= 5:
    # Use a for loop to draw a square
    for i in range(4):
        forward(100)
        left(90)
else:
    # Use a for loop to draw a triangle
    for i in range(3):
        forward(100)
        left(120)

# 6. Keep the turtle window open until the user clicks
exitonclick()
