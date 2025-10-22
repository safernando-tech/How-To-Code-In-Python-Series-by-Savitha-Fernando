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
    
    # Use .pop() so it doesn't crash if the key isn't found.
    # We assign the result to 'deleted_value' to see if anything was actually deleted.
    deleted_value = vault.pop(key_to_delete, None) 

    if deleted_value:
        print(f"Secret '{key_to_delete}' has been permanently deleted.")
    else:
        print(f"Error: Secret '{key_to_delete}' not found in the vault.")
