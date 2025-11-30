# Module 4 Portfolio Milestone + Module 6 Portfolio Milestone "ItemtoPruchase & ShoppingCart Class" + Module 8 Portfolio Project

class ItemToPurchase:
    """Create ItemtoPurchase class with item name, price, quantity, and description"""
    # Constructor function
    def __init__(self, item_name="none", item_price=0.0, item_quantity=0, item_description="none"):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def print_item_cost(self):
        """Prints the item and its calculated cost."""
        total_cost = self.item_price * self.item_quantity
        # Print name, quantity, price & total cost of item
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price:.2f} = ${total_cost:.2f}")
    
    def print_item_description(self):
        """Prints the item's name and description."""
        print(f"{self.item_name}: {self.item_description}")


class ShoppingCart:
    """Create ShoppingCart class with a customer and a list of items."""
    def __init__(self, customer_name="none", current_date="November 16th, 2025"):
        # Adds paramater constructor for customer name and date
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item):
        """Adds an item to cart_items list."""
        self.cart_items.append(item)

    def remove_item(self, item_name):
        """Removes item from cart_items list by name. Outputs message if not found."""
        item_found = False
        for item in self.cart_items:
            if item.item_name == item_name:
                self.cart_items.remove(item)
                item_found = True
                print("Item succesfully removed!")
                break
        if not item_found:
            print("Item not found in cart. Nothing removed.")

    def modify_item(self, modified_item):
        """
        Modifies an item's description, price, and/or quantity if found in the cart."""
        item_found = False
        for item in self.cart_items:
            if item.item_name == modified_item.item_name:
                # Check for and apply non-default changes
                if modified_item.item_description != "none":
                    item.item_description = modified_item.item_description
                if modified_item.item_price != 0.0:
                    item.item_price = modified_item.item_price
                if modified_item.item_quantity != 0:
                    item.item_quantity = modified_item.item_quantity
                item_found = True
                break
        if not item_found:
            print("Item not found in cart. Nothing has been modified.")

    def get_num_items_in_cart(self):
        """Returns quantity of all items in cart."""
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        """Determines and returns the total cost of items in cart."""
        return sum(item.item_price * item.item_quantity for item in self.cart_items)

    def print_total(self):
        """Outputs total of objects in cart."""
        print("OUTPUT SHOPPING CART")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
            print(f"Number of Items: {self.get_num_items_in_cart()}")
            print()
            for item in self.cart_items:
                item.print_item_cost()
            print(f"Total: ${self.get_cost_of_cart():.2f}")

    def print_descriptions(self):
        """Outputs each item's description."""
        print("OUTPUT ITEMS' DESCRIPTIONS")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
            print()
            print("Item Descriptions")
            for item in self.cart_items:
                item.print_item_description()

# function to prompt user when an invalid float is entered
def get_valid_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numerical price (e.g., 2.50).")

def get_valid_int_input(prompt):
    #Function to prompt user when a non valid integer is entered
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer quantity (e.g., 3).")

def print_menu(cart):
    #function for print_menu()
    options = ['a', 'r', 'c', 'i', 'o', 'q']
    choice = ''
    while choice != 'q':
        print("\nMENU")
        print("a - Add item to cart")
        print("r - Remove item from cart")
        print("c - Change item quantity")
        print("i - Output items' descriptions")
        print("o - Output shopping cart")
        print("q - Quit")
        print()
        choice = input("Choose an option: ").lower()

        # Validate input
        while choice not in options:
            print("Invalid option. Please choose from the menu.")
            choice = input("Choose an option: ").lower()

        if choice == 'a':  # Already in Portfolio Milestone 2. Requirement 8
            print("\nADD ITEM TO CART")
            name = input("Enter the item name: ")
            desc = input("Enter the item description: ")
            price = get_valid_float_input("Enter the item price: ")
            quantity = get_valid_int_input("Enter the item quantity: ")
            new_item = ItemToPurchase(name, price, quantity, desc)
            cart.add_item(new_item)
            print(" ")
            print("Item succesfully added!")
            print("-" * 50)

        elif choice == 'r': # Already in Portfolio Milestone 2. Requirement 9
            print("\nREMOVE ITEM FROM CART")
            name = input("Enter name of item to remove: ")
            cart.remove_item(name)
            print(" ")
            print("-" * 50)


        elif choice == 'c': # Already in Portfolio Milestone 2. Requirement 10
            print("\nCHANGE ITEM QUANTITY")
            name = input("Enter the item name: ")
            # Check if the item exists first for a better user experience
            item_found_in_cart = any(item.item_name == name for item in cart.cart_items)
            if item_found_in_cart:
                quantity = get_valid_int_input("Enter the new quantity: ")
                # Create a temporary item object with just the name and new quantity for modification
                modified_item_data = ItemToPurchase(name, item_quantity=quantity) 
                cart.modify_item(modified_item_data)
                print(" ")
                print("Item's quantity succesfully modified!")
                print("-" * 50)
            else:
                print(" ")
                print("Item not found in cart. Nothing has been modified.")
                print("-" * 50)


        elif choice == 'i':
            print("-" * 50)
            print("\n") # Formatting newline
            cart.print_descriptions()
            print("-" * 50)

        elif choice == 'o':
            print("-" * 50)
            print("\n") # Formatting newline
            cart.print_total()
            print("-" * 50)
        
        # 'q' is handled by the while loop condition


def main():
    """Main function demonstrating the initial steps with robust input handling, then the menu system."""

    print("Let's create a shopping cart!")
    # Get customer info to initialize the cart
    cust_name = input("First, input your name:") # Was already in Portfolio Milestone 2. Requirement Step 7
    today_date = input("Please enter today's date (e.g., November 1, 2025): ") # Was already in Portfolio Milestone 2. Requirement Step 7
    print(" ")
    print("-" * 50)
    print(f"Customer name: {cust_name}") # Requirement Step 7. print customer name
    print(f"Today's date: {today_date}") # Requirement Step 7. print today's date
    my_cart = ShoppingCart(cust_name, today_date) # Create an object of type ShoppingCart
    
    # Call the print_menu function to start the interactive loop
    print_menu(my_cart)


if __name__ == "__main__":
    main()
