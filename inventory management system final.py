import sys

inventory = {}

def add_item():
    name = input("Enter item name: ").strip().lower()
    if name in inventory:
        print(f"Item '{name}' already exists. Use update to change it.")
    else:
        try:
            qty = int(input("Enter quantity: "))
            price = float(input("Enter price per unit: "))
            
            if qty < 0 or price < 0:
                print("Error: Quantity and price cannot be negative.")
            else:
                inventory[name] = {'quantity': qty, 'price': price}
                print(f"Successfully added {name.capitalize()}.")
        except ValueError:
            print("Invalid input! Quantity must be an integer and price a number.")

def update_item():
    name = input("Enter the item name to update: ").strip().lower()
    if name in inventory:
        print(f"Current details for {name.capitalize()}: {inventory[name]}")
        try:
            qty = int(input("Enter new quantity: "))
            price = float(input("Enter new price: "))
            
            if qty < 0 or price < 0:
                print("Error: Quantity and price cannot be negative.")
            else:
                inventory[name] = {'quantity': qty, 'price': price}
                print(f"Updated {name.capitalize()} successfully.")
        except ValueError:
            print("Invalid input. Update failed.")
    else:
        print("Item not found.")

def search_item():
    name = input("Enter the item name to search: ").strip().lower()
    if name in inventory:
        details = inventory[name]
        print(f"\nItem Found: {name.capitalize()}")
        print(f"Quantity: {details['quantity']}")
        print(f"Price: ₹{details['price']:.2f}")
    else:
        print(f"Item '{name}' not found in inventory.")

def display_inventory():
    if not inventory:
        print("\nInventory is currently empty.")
        return

    print("\n" + "-"*40)
    print(f"{'Item Name':<15} {'Quantity':<10} {'Price':<10}")
    print("-"*40)
    for name, details in inventory.items():
        print(f"{name.capitalize():<15} {details['quantity']:<10} ₹{details['price']:<10.2f}")
    print("-"*40)

def main():
    while True:
        print("\n--- Inventory Management System ---")
        print("1. Add Item")
        print("2. Update Item")
        print("3. Search Item")
        print("4. Display Inventory")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ")
        
        if choice == '1':
            add_item()
        elif choice == '2':
            update_item()
        elif choice == '3':
            search_item()
        elif choice == '4':
            display_inventory()
        elif choice == '5':
            print("Exiting system. Goodbye!")
            sys.exit()
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()