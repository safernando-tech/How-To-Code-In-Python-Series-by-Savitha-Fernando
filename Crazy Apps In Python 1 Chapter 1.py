import json 

# --- FUNCTIONS START HERE ---

# Function 1: Gets input from the user with a specific prompt
def get_info(prompt):
 user_input = input(prompt + ": ")
 return user_input 

# --- MAIN PROGRAM START ---
# The main dictionary to hold all the user's information
data_vault = {} 

# Get the first three pieces of information and save them!
data_vault["User Name"] = get_info("Please enter your name")
data_vault["Favorite Color"] = get_info("What is your favorite color")
data_vault["Secret Number"] = get_info("What is your secret lucky number")

# Print the dictionary to see the results
print("\n--- YOUR VAULT DATA ---")
print(data_vault)
