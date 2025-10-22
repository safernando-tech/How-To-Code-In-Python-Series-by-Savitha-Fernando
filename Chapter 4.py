def main_menu():
    # 1. Load the data when the app starts
    vault = load_data()
    print("Welcome to the Secure Info Vault!")
    
    # 2. Start the main loop (runs forever until we tell it to break!)
    while True:
        print("\n--- MENU ---")
        print("1: View current secrets")
        print("2: Add new secret")
        print("3: Exit and Save")
        
        choice = get_info("Enter your choice (1, 2, or 3)")
        
        if choice == '1':
            # View secrets (using a for loop to print keys and values)
            if vault:
                print("\n--- CURRENT SECRETS ---")
                for key, value in vault.items():
                    print(f"{key}: {value}")
            else:
                print("Your vault is empty! Add a secret first.")
                
        elif choice == '2':
            # Add a new secret 
            new_key = get_info("Enter a label for your secret (e.g., Website login)")
            new_value = get_info(f"Enter the secret information for '{new_key}'")
            vault[new_key] = new_value
            print(f"Secret '{new_key}' added!")
            
        elif choice == '3':
            # Exit the loop and save the data
            save_data(vault)
            print("Thank you for using the Vault! Goodbye.")
            break # This stops the while True loop
            
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

# --- FINAL STEP: CALL THE MAIN MENU TO START THE APP ---
# This single line runs the whole application!
main_menu()
