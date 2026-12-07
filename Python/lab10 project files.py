# This is a script of SFautomate
# PROJECT 30th Nov 2026 #FILE edition
name ="SFautomate" #defining name for headings
student_ID = "n100100" #defining student name for headings

output_file = open("inventory_output.txt", "w")
output_file.write("%99s\n" % name) #printing name for heading, 99 spaces, for alignment right
output_file.write("%99s\n" % student_ID) #printing student ID for heading, 99 spaces, for alignment right
output_file.write("\n")

#storing inventory records
inventory = {}
#helper line of stars for output
stars="*" * 99

#function to add or update inventory items #menu item 1
def add_item(inventory):

    #get item information from user
    item_name = input("Enter item name: ")
    serial_code = input("Enter serial code: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    #check if inventory is empty
    if len(inventory) == 0:
        output_file.write("Items Inventory does not have any items... Adding new items\n")
        #add first item to inventory
        inventory[serial_code] = {"name": item_name,"quantity": quantity,"price": price}
        output_file.write("New item added\n")

    else:
        #check if item already exists
        output_file.write("Searching if item already exists in the items inventory...\n")
        if serial_code in inventory:
            #update quantity
            old_quantity = inventory[serial_code]["quantity"]
            inventory[serial_code]["quantity"] = old_quantity + quantity

            #update price only if new price is higher
            if price > inventory[serial_code]["price"]:
                inventory[serial_code]["price"] = price
                output_file.write("Price updated...\n")
            output_file.write("Quantity updated...\n")

        else:
            #add new item to inventory
            output_file.write("Item is not in inventory... Adding new item to inventory...\n")
            inventory[serial_code] = {"name": item_name, "quantity": quantity, "price": price}
            output_file.write("New item added\n")

#function to display all inventory items #menu item2
def display_inventory(inventory):

    #check if inventory is empty
    if len(inventory) == 0:
        output_file.write("There are no items in inventory...\n")

    else:
        #display report heading
        output_file.write(stars + "\n")
        output_file.write("%30s %20s %15s %20s\n" %
                          ("Item name", "Item Serial code", "Item quantity", "Item price per unit"))
        #display (all) inventory items
        for serial_code in inventory:
            output_file.write("%30s %20s %15d %20.2f\n" %
                              (inventory[serial_code]["name"], serial_code,
                               inventory[serial_code]["quantity"], inventory[serial_code]["price"]))
        #display report footer
        output_file.write(stars + "\n")

#function to search for an inventory item #menu item 3
def search_item(inventory):

    #check if inventory is empty
    if len(inventory) == 0:
        output_file.write("Cant search for item, there are no items in inventory...\n")

    else:
        #ask serial code from user
        search_code = input("Enter Serial Code: ")

        #check if item with serial code exists in inventory
        if search_code in inventory:
            #display item information
            output_file.write("Item exists in inventory...\n")
            output_file.write(stars + "\n")
            output_file.write("%30s %20s %15s %20s\n" %
                              ("Item name","Item Serial code","Item quantity",
                               "Item price per unit"))
            output_file.write("%30s %20s %15d %20.2f\n" %
                              (inventory[search_code]["name"],search_code,
                               inventory[search_code]["quantity"],
                               inventory[search_code]["price"]))
            output_file.write(stars + "\n")
        else:
            #item not found message
            output_file.write("Item with Serial Code " + search_code + " is not in inventory\n")

#display menu until user chooses to exit
while True:
    #display menu options
    menu =  """  
        1. Add Item in inventory
        2. Display inventory items
        3. Search inventory item by Serial code
        4. End application
            """
    #wait for user menu selection
    choice = int(input(menu + "\nplease choose an option: "))
    #display chosen menu point
        #needed print as part of user interaction
    print("you chose", choice)
    #user chooses menu point 1
    if choice == 1:
        add_item(inventory) #call function1
    #user chooses menu point 2
    elif choice == 2:
        display_inventory(inventory) #call function2
    #user chooses menu point 3
    elif choice == 3:
        search_item(inventory) #call function3
    #user chooses menu point 4
    elif choice == 4:
        output_file.write("Ending application...\n")
        output_file.close()
        break
    else: #user chooses invalid menu point
        #needed print as part of user interaction
        print("Enter valid choice")