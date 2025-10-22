import json 

# --- FUNCTIONS START HERE (Defines all tools the app needs) ---

def get_info(prompt):
 """(Chapter 1) Prompts the user for input and returns the result."""
 user_input = input(prompt + ": ")
 return user_input 

def load_data():
 """(Chapter 3) Tries to load the dictionary from the JSON file. Returns an empty dict if the file is not found."""
 # We use try/except to handle the case where the file doesn't exist yet!
 try:
 # Open the file in 'read' mode ('r')
 file = open("vault_secrets.json", "r")
 data = json.load(file)
 file.close()
 return data
 except FileNotFoundError:
 print("Vault file not found. Starting a new vault.")
 return {} # Start with an empty dictionary

def save_data(data):
 """(Chapter 2) Writes the current data dictionary to the JSON file."""
 # Open a file named 'vault_secrets.json' in 'write' mode ('w')
 file = open("vault_secrets.json", "w")
 
 # Use json.dump() to write the whole dictionary to the file (indent=4 makes it look neat!)
 json.dump(data, file, indent=4)
 
 file.close()
 print("Data saved successfully!")

def delete_secret(vault):
 """(Chapter 5) Allows the user to delete an item from the vault safely using .pop()."""
 if not vault:
 print("\nVault is empty, nothing to delete!")
 return
 
 print("\n--- SECRETS TO DELETE ---")
 # Show the user the available keys (labels)
 for key in vault.keys():
 print(f"- {key}")

 key_to_delete = get_info("Enter the label of the secret you want to delete")
 
 # Use .pop() so it doesn't crash if the key isn't found
 deleted_value = vault.pop(key_to_delete, None) 

 if deleted_value:
 print(f"Secret '{key_to_delete}' has been permanently deleted.")
 else:
 print(f"Error: Secret '{key_to_delete}' not found in the vault.")
 import json 

# --- FUNCTIONS START HERE (Defines all tools the app needs) ---

def get_info(prompt):
 """(Chapter 1) Prompts the user for input and returns the result."""
 user_input = input(prompt + ": ")
 return user_input 

def load_data():
 """(Chapter 3) Tries to load the dictionary from the JSON file. Returns an empty dict if the file is not found."""
 # We use try/except to handle the case where the file doesn't exist yet!
 try:
 # Open the file in 'read' mode ('r')
 file = open("vault_secrets.json", "r")
 data = json.load(file)
 file.close()
 return data
 except FileNotFoundError:
 print("Vault file not found. Starting a new vault.")
 return {} # Start with an empty dictionary

def save_data(data):
 """(Chapter 2) Writes the current data dictionary to the JSON file."""
 # Open a file named 'vault_secrets.json' in 'write' mode ('w')
 file = open("vault_secrets.json", "w")
 
 # Use json.dump() to write the whole dictionary to the file (indent=4 makes it look neat!)
 json.dump(data, file, indent=4)
 
 file.close()
 print("Data saved successfully!")

def delete_secret(vault):
 """(Chapter 5) Allows the user to delete an item from the vault safely using .pop()."""
 if not vault:
 print("\nVault is empty, nothing to delete!")
 return
 
 print("\n--- SECRETS TO DELETE ---")
 # Show the user the available keys (labels)
 for key in vault.keys():
 print(f"- {key}")

 key_to_delete = get_info("Enter the label of the secret you want to delete")
 
 # Use .pop() so it doesn't crash if the key isn't found
 deleted_value = vault.pop(key_to_delete, None) 

 if deleted_value:
 print(f"Secret '{key_to_delete}' has been permanently deleted.")
 else:
 print(f"Error: Secret '{key_to_delete}' not found in the vault.")
