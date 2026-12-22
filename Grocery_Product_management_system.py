
from collections import deque

# Hash Map and Set
products = {}
product_codes = set()

# Queue
orders = deque()

# Stack
history = []

# Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None # apple-->mango-->banana-->none

    def add(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

linked_products = LinkedList()

# Tree (Product Categories)
categories = {
    "Grocery": {
        "Food": ["Rice", "Wheat", "Sugar"],
        "Drinks": ["Milk", "Juice", "Water"],
        "Snacks": ["Biscuits", "Chips"]
    }
}

# Main Menu
while True:
    print("\n===== GROCERY SHOP SYSTEM =====")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Add Customer Order")
    print("4. Process Order")
    print("5. View Previous Product")
    print("6. Display Linked List")
    print("7. Display Categories")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        code = input("Enter product code: ")

        if code in product_codes:
            print("Product code already exists!")
        else:
            name = input("Enter product name: ")
            quantity = int(input("Enter quantity: "))

            products[code] = {
                "name": name,
                "quantity": quantity
            }

            product_codes.add(code)
            linked_products.add(name)

            print("Product added successfully!")

    elif choice == "2":
        code = input("Enter product code to search: ")

        if code in products:
            print("Product:", products[code]["name"])
            print("Quantity:", products[code]["quantity"])

            history.append(code)
        else:
            print("Product not found!")

    elif choice == "3":
        order = input("Enter customer order: ")
        orders.append(order)
        print("Order added successfully!")

    elif choice == "4":
        if orders:
            print("Processing Order:", orders.popleft())
        else:
            print("No orders available!")

    elif choice == "5":
        if len(history) >= 2:
            history.pop()
            previous_code = history[-1]

            print("Previous Product:",
                  products[previous_code]["name"])
        else:
            print("No previous product available!")

    elif choice == "6":
        print("Linked List of Products:")
        linked_products.display()

    elif choice == "7":
        print("\nProduct Categories:")

        for category, subcategories in categories.items():
            print(category)

            for subcategory, items in subcategories.items():
                print("  ", subcategory, ":", items)

    elif choice == "8":
        print("Thank you for using Grocery Shop System!")
        break

    else:
        print("Invalid choice! Please try again.")













