def load_data():
     # We use try/except to handle the case where the file doesn't exist yet!
     try:
            # 1. OPEN: Open the file in 'read' mode ('r').
            file = open("vault_secrets.json", "r")
 
            # 2. READ: Use json.load() to read the dictionary out of the file.
            data = json.load(file)
 
            # 3. CLOSE: Close the file.
            file.close()
            return data # Send the loaded dictionary back
 
      # EXCEPT: If the file is not found (first time running), return an empty         
       dictionary
       except FileNotFoundError:
             print("Vault file not found. Starting a new vault.")
             return {} # Returns an empty dictionary to start fresh
