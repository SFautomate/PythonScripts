# This is a script of SFautomate
# Lab 7 16th Nov 2026
name =("SFautomate") #defining name for headings
my_student_ID = "n100100" #defining student name for headings
organization = "University College" #defining org ID for heading
print("%99s" % name) #printing name for heading, 99 spaces, for alignment right
print("%99s" % my_student_ID) #printing student ID for heading, 99 spaces, for alignment right

students = []

while True:
    #menu options display UI
    menu =  """  
        a) Type 'add' to register a student with unique student ID
        b) Type 'display' all registered students and their programs
        c) Type 'search' to search student from the registration list
        d) type 'withdraw' to withdraw student from the registration list
        e) Type 'end' to end application
        
        Now, enter your option:
            """

    option = input(menu).lower() #wait for user menu selection
    #defining what happens if user chooses menu option 1
    if option == "add":

        first_name = input("Enter first name: ")
        last_name = input("Enter last name: ")
        student_ID = input("Enter student ID: ")
        program_ID = input("Enter program that student enrolls in: ")

        found = False #variable to check if student ID already exists

        for student in students: #search all registered students
            if student[2] == student_ID: #compare existing student ID with entered ID
                found = True #student ID found in registration list
        if found: #if student ID exists
            print("Student is already registered")
        else:     #if student ID not exists
            students.append([first_name, last_name, student_ID, program_ID]) #add student to list
            print("Student added successfully")

    elif option == "display":  #user chooses menu point 2
            # check if student information maybe empty and give feedback
        if len(students) == 0: #check if registration list empty
            print("Registration list is empty")
        else:
            print("%15s %15s %15s %30s" % ("First Name","Last Name","Student ID","Program ID")) #display headings

            for student in students: #display each registered student
                print("%15s %15s %15s %30s" % (student[0],student[1],student[2],student[3])) #display student details

    elif option == "search":  #user chooses menu point 3
        if len(students) == 0: #check if registration list empty
            print("Registration list is empty")
        else:
            search = input("Enter student ID: ")
            found = False #variable whether student is found
            for student in students: #search all registered students
                if student[2] == search: #compare entered ID with current registrations
                    found = True #student found
                    print("%15s %15s %15s %30s" % ("First Name", "Last Name", "Student ID", "Program ID")) #display headings
                    print("%15s %15s %15s %30s" % (student[0], student[1], student[2], student[3])) #display student details

            if found == False: #display message if studentID was not found
                print("Student is not registered")

    elif option == "withdraw":  #user chooses menu point 4
        if len(students) == 0: #check if registration list empty
            print("Registration list is empty")
        else:
            withdraw = input("Enter student ID: ")
            found = False #variable whether student is found
            for student in students: #search all registered students
                if student[2] == withdraw: #compare entered ID with current registrations
                    found = True #student found
                    students.remove(student) #remove student from list
                    print("Student withdrawn successfully")
                    break #exit loop after student is removed

            if found == False:
                print("Student is not registered")

    elif option == "end":  # User chooses menu point 5
        print("Ending application")  # adding reason to chosen feedback
        break  # end application
    else:
        print("Please enter a valid input")