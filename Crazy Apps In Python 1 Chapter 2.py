def save_data(data):
     # 1. OPEN: Open a file named 'vault_secrets.json' in 'write' mode ('w'). 
     file = open("vault_secrets.json", "w")
 
     # 2. WRITE: Use json.dump() to write the whole dictionary (data) into the file.
     json.dump(data, file, indent=4)
 
     # 3. CLOSE: Always close the file to make sure the data is saved!
     file.close()
     print("Data saved successfully!")

# Now, we would call save_data(data_vault) after collecting information.
