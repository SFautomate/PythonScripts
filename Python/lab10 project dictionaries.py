# This is a script of SFautomate
# PROJECT 27th Nov 2026
name =("SFautomate") #defining name for headings
student_ID = "n100100" #defining student name for headings
print("%99s" % name) #printing name for heading, 99 spaces, for alignment right
print("%99s" % student_ID) #printing student ID for heading, 99 spaces, for alignment right

# storing inventory records
inventory = {}
#helper line of stars for output
stars="*" * 99

def add_item(inventory):

    item_name = input("Enter item name: ")
    serial_code = input("Enter serial code: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    if len(inventory) == 0:
        print("Items Inventory does not have any items .... Adding new items")
        inventory[serial_code] = {"name": item_name,"quantity": quantity,"price": price}
        print("New item added")

    else:
        print("Searching if item already exists in the items inventory ...")
        if serial_code in inventory:
            old_quantity = inventory[serial_code]["quantity"]
            inventory[serial_code]["quantity"] = old_quantity + quantity
            if price > inventory[serial_code]["price"]:
                inventory[serial_code]["price"] = price
                print("Price updated...")
            print("Quantity updated...")
        else:
            print("Item is not in inventory... Adding new item to inventory...")
            inventory[serial_code] = {"name": item_name,"quantity": quantity,"price": price}


def display_inventory(inventory):
    if len(inventory) == 0:
        print("There are no items in inventory...")

    else:
        print("*" * 90)
        print("%30s %20s %15s %20s" %
                  ("Item name","Item Serial code","Item quantity","Item price per unit"))

        for serial_code in inventory:
            print("%30s %20s %15d %20.2f" %
                (inventory[serial_code]["name"],serial_code,
                inventory[serial_code]["quantity"],
                inventory[serial_code]["price"]))
        print("*" * 90)


def search_item(inventory):
    if len(inventory) == 0:
        print("There are no items in inventory")
    else:
        search_code = input("Enter Serial Code: ")
        if search_code in inventory:
            print("Item exists in inventory...")
            print("*" * 90)
            print("%30s %20s %15s %20s" %
                  ("Item name","Item Serial code","Item quantity","Item price per unit"))
            print("%30s %20s %15d %20.2f" %
                  (inventory[search_code]["name"],search_code,
                   inventory[search_code]["quantity"],
                   inventory[search_code]["price"]))
            print("*" * 90)
        else:
            print("Item with Serial Code", search_code, "is not in inventory")


#showing  menu until the user chooses exit
while True:
    # Menu options display UI
    menu =  """  
        1. Add Item in inventory
        2. Display inventory items
        3. Search inventory item by Serial code
        4. End application
            """
    #wait for user menu selection
    choice = int(input(menu + "\nplease choose an option: "))
    # display chosen menu point
    print("you chose", choice)
    #user chooses menu point 1
    if choice == 1:
        add_item(inventory)
    #user chooses menu point 2
    elif choice == 2:
        display_inventory(inventory)
    #user chooses menu point 3
    elif choice == 3:
        search_item(inventory)
    #user chooses menu point 4
    elif choice == 4:
        print("Ending application...")
        break
    else: #user chooses invalid menu point
        print("Enter valid choice")