# This is a program of SFautomate
# week13 1st Dec 2026 - Lab 09

name = "SFautomate" #student name for heading
student_ID = "n100100" #student id for heading
print("%99s" % name)  #display student name
print("%99s" % student_ID) #display student id

clients = "" # data string for client information

def display_menu():
    print() #blank line before menu
    print("1. Register a new client")
    print("2. Client Login")
    print("3. Display all clients")
    print("4. End Application")
    print() #blank line after menu

def menu_choice():
    option = int(input("Enter your choice now: ")) #read menu choice
    return option                                 #return option to main function

def check_email_exists(data, email):
    if email in data: #checking if email exists
        return True
    else:
        return False

def check_domain(email):
    if "@innovatives.ca" in email: #email validation domain
        return True
    else:
        return False

def register_client(data):
    #read client information
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    email = input("Enter your email address: ")

    #email validation domain
    if check_domain(email) == False:
        print("Not valid domain name used for username or email ID")
        return data

    #checking if email exists
    if check_email_exists(data, email) == True:
        print("Client username or email ID already exists")
        print("Enter your information again with new email or user name")
        return data

    #add client information to data string
    data = data + first_name + "," + last_name + "," + email + "\n"
    #return client information back to main function
    return data


def client_login(data):
    #read username for login
    email = input("Enter valid username: ")
    #check if username exists
    if email in data:
        print("User name is correct - user logged in")
    else:
        print("Username not found")

def display_clients(data):
    #check if any registered clients
    if data == "":
        print("No clients registered")

    else:
        print()  #display column headings
        print("%15s %15s %30s" % ("First Name", "Last Name", "Username"))
        print()

        #processing each client line
        #separate first name, last name and email
        for client in data.split("\n"):
            #skip empty line at end of data string
            if client != "":
                #split clients information at each comma and store the parts in a list
                details = client.split(",")
                first_name = details[0]
                last_name = details[1]
                email = details[2]
                #display client information
                print("%15s %15s %30s" % (first_name, last_name, email))
        print()

#function to end the application
def end_application():
    print("Application ending...")

#main function of the program
def main():

    #registered clients place
    clients = ""

    #display menu until user chooses to exit
    while True:

        #display menu and get user choice
        display_menu()
        choice = menu_choice()

        #register new client
        if choice == 1:
            clients = register_client(clients)

        #login existing client
        elif choice == 2:
            client_login(clients)

        #display all registered clients
        elif choice == 3:
            display_clients(clients)

        #end application
        elif choice == 4:
            end_application()
            break

        #invalid menu choice
        else:
            print("Not a valid choice...")
            print("Enter correct choice...")
            print()

#call main function / start program
main()