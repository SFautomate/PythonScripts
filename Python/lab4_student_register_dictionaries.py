# This is a script of SFautomate
# Lab 8 26th Nov 2026
name =("SFautomate") #defining name for headings
student_ID = "n100100" #defining student name for headings
print("%99s" % name) #printing name for heading, 99 spaces, for alignment right
print("%99s" % student_ID) #printing student ID for heading, 99 spaces, for alignment right


students = {} #defining student variable
# returning to show  menu until the user chooses exit
while True:
    # Menu options display UI
    menu =  """  
    a) Type 'add' to register student at the institution"
    b) Type 'display' to display information of all registered students"
    c) Type 'search_by_email' to search a student based on email ID"
    d) Type 'search_by_ID' to search student based on student ID"
    e) Type 'withdraw' to withdraw student from the registration list"
    f) Type 'end' to end the application"
    """
    option = input(menu).lower()  #wait for menu selection
    #user enters option a
    if option == "add":

        first_name = input("Enter first name: ")  #store student's first name
        last_name = input("Enter last name: ")  #store student's last name
        student_ID = input("Enter student ID: ")  #store student ID for registration
        email = input("Enter email address: ")  #store student email address

        #Bonus validation:
        #make sure the email at least looks like an email.
        while "@" not in email or "." not in email:
            print("Invalid email address")  #display error message because invalid email
            email = input("Enter email address: ")  #ask to enter email again

        program_name = input("Enter program that student plans to enroll: ")  #asking program choice

        duplicate_ID = False  #flag used to check if student ID already exists
        duplicate_email = False  #flag used to check if email already exists

        #check if duplicate student ID
        if student_ID in students:
            duplicate_ID = True  #student ID already registered

        #check if duplicate email
        for student in students.values():
            if student["email"] == email:
                duplicate_email = True  #email already registered

        #display error if student ID already exist
        if duplicate_ID:
            print("Student having student ID", student_ID, "is already enrolled")
            print("Cannot re-enroll the student")

        #display error if email already exists
        elif duplicate_email:
            print("Incorrect student email address")
            print("Cannot register the student")

        #add student if no errors
        else:
            students[student_ID] = {"first_name": first_name,"last_name": last_name,"email": email,"program": program_name}
            print("Student is now registered at the institution")


    #user enters option b
    elif option == "display":  #user chooses menu point 2
        #check if student information maybe empty and give feedback
        if len(students) == 0:  #check if registration list empty
            print("No students registered to display at this time...")
        else:
            print("%15s %15s %15s %25s %20s" % #display heading for registered students
            ("First Name","Last Name","Student ID","Email","Program"))
            for student_ID, student in students.items():
                print("%15s %15s %15s %25s %20s" % #display each registered student
                (student["first_name"],student["last_name"],student_ID,student["email"],student["program"]))


    #user enters option c
    elif option == "search_by_email":
        if len(students) == 0:
            print("There are no students in the system, so cannot search student by email...")
        else:
            #asking email address to search
            email = input("Enter email address to search: ")
            found = False #flag if email was found
            #search all registered students for matching email
            for student_ID, student in students.items():
                if student["email"] == email:
                    print("Student is enrolled in the system...")
                    print("%15s %15s %15s %25s %20s" % #display heading
                          ("First Name", "Last Name", "Student ID", "Email", "Program"))
                    print("%15s %15s %15s %25s %20s" % #display matching student information
                          (student["first_name"],student["last_name"],student_ID,student["email"],student["program"]))
                    found = True #email found in registration system
            if found == False: #display message if email was not found
                print("Student with email address", email,
                      "is not enrolled in the system")


    #user enters option d
    elif option == "search_by_id":
        if len(students) == 0: #check if there are any students in the system
            print("There are no students in the system, so cannot search student by student ID...")
        else:
            student_ID = input("Enter student ID to search: ") #getting student ID to search
            if student_ID in students: #check if student ID exists in dictionary
                student = students[student_ID]
                print("Student found")
                print("%15s %15s %15s %25s %20s" %  #display heading
                      ("First Name", "Last Name", "Student ID", "Email", "Program"))
                print("%15s %15s %15s %25s %20s" % #display matching student information
                      (student["first_name"],student["last_name"],student_ID,student["email"],student["program"]))
            else: #display message if student ID was not found
                print("Student with student ID", student_ID,"is not enrolled in the system")


    #user enters option e
    elif option == "withdraw":

        if len(students) == 0: #check if any students in the system
            print("There are no students in the system, so cannot withdraw student from the system...")
        else:
            #asking student ID to withdraw
            student_ID = input("Enter student ID to withdraw: ")
            #check if student ID exists in dictionary
            if student_ID in students:
                del students[student_ID] #remove student from dictionary
                print("Student withdrawn successfully")
            else:
                print("Student ID not found")


    #user enters option f
    elif option == "end":
        print("Application ending now")
        break #terminate program loop

    #user enters invalid option
    else:
        #display invalid menu option message
        print("Enter valid choice of options as given in the menu options...")