import pyperclip
from generator import generate_password, check_password_strength
from storage import PasswordStorage
import getpass

def print_menu():
    print("\n=== Password Manager ===")
    print("1. Generate new password")
    print("2. Save password")
    print("3. Get password")
    print("4. List all services")
    print("5. Delete password")
    print("6. Exit")
    print("========================")

def main():
    print("Welcome to Password Manager!")
    master_password = getpass.getpass("Enter your master password: ")
    
    storage = PasswordStorage(master_password)
    
    while True:
        print_menu()
        choice = input("\nChoose an option (1-6): ")
        
        if choice == "1":
            length = int(input("Password length (default 12): ") or 12)
            password = generate_password(length)
            strength = check_password_strength(password)
            print(f"\nGenerated password: {password}")
            print(f"Strength: {strength}")
            pyperclip.copy(password)
            print("✓ Copied to clipboard!")
        
        elif choice == "2":
            service = input("Service name (e.g., Gmail): ")
            username = input("Username/Email: ")
            password = getpass.getpass("Password: ")
            storage.save_password(service, username, password)
        
        elif choice == "3":
            service = input("Service name: ")
            result = storage.get_password(service)
            if result:
                print(f"\nUsername: {result['username']}")
                print(f"Password: {result['password']}")
                pyperclip.copy(result['password'])
                print("✓ Password copied to clipboard!")
            else:
                print(f"✗ No password found for {service}")
        
        elif choice == "4":
            services = storage.list_services()
            if services:
                print("\nSaved services:")
                for s in services:
                    print(f"  - {s}")
            else:
                print("No saved passwords yet")
        
        elif choice == "5":
            service = input("Service name to delete: ")
            storage.delete_password(service)
        
        elif choice == "6":
            print("Goodbye!")
            break
        
        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()