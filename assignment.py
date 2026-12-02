# Ellie Khoo
# AM

workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()

# function to display menu
def display_menu():
    print()
    print("=============== HACKATHON CHECK-IN ===============")
    print()
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")
    print()

    user_choice = (input("Enter your choice: ")).strip()
    valid_choices = ["1","2","3","4","5","6","7","8","9","10"]

    #check if user's choice is valid, otherwise continues asking 
    while user_choice not in valid_choices:
        print("Invalid option!")
        print()
        user_choice = (input("Enter your choice: ")).strip()
    
    return user_choice

user_choice = display_menu()

# function for option 1 to show user available workshops
# uses for loop, workshops list, and enumerate to display numbered list of workshops
def view_workshops(workshops):
    for index, workshop in enumerate(workshops):
        print(f"{index + 1}. {workshop}")

# function for option 2 to allow user to look up registration
# uses conditional to check if student's name is in registrations dictionary
# displays student's workshop is found and not found if student isn't found
def look_up_registration(registrations):
    print()
    found = False
    student_name = ((input("Enter the student's name: ")).lower()).strip()

    while student_name == "":
        print("Name cannot be empty!")
        print()
        student_name = ((input("Enter the student's name: ")).lower()).strip()


    for name in registrations:
        if name == student_name:
            print(f"Workshop: {registrations[name]}")
            found = True
    
    if found == False:
        print("Student not found.")

# function for option 3 to see if user is found
# if user is found, checks if they are checked in, if not, check them in
# otherwise display that student wasn't found
def check_in_student(registrations, checked_in):
    print()
    found = False
    student_name = ((input("Enter the student's name: ")).lower()).strip()

    while student_name == "":
        print("Name cannot be empty!")
        print()
        student_name = ((input("Enter the student's name: ")).lower()).strip()

    for name in registrations:
        if name == student_name:
            found = True

    if found == True:
        if student_name in checked_in:
            print("This student is already checked in.")
        else:
            print(f"{student_name} was checked in.")
            checked_in.add(student_name)
    else:
        print("Student not found.")

# function for option 4
# uses set difference to get list of students that are not checked in
# displays how many students are registered, checked in, and not checked in
# displays name of students not checked in in alphabetical order
# displays how many students are registered for each workshop and how many are checked in using dictionary
def view_attendance_report(checked_in, registrations):
    names_list = set(registrations)
    difference = names_list.difference(checked_in)
    print()
    print("=============== ATTENDANCE REPORT ===============")
    print()
    print(f"Registered students: {len(names_list)}")
    print(f"Checked in: {len(checked_in)}")

    if len(difference) == 0:
        print()
        print("Everyone is checked in!")
    else:
        print(f"Still waiting for: {len(difference)}")
        print()
        
        # call function to sort into alphabetical order
        sorted_difference = sorted(difference)
        
        # print not checked in students in alphabetical order
        for name in sorted_difference:
            print(f"- {name}")
    
    print()
    print("=============== ATTENDANCE BY WORKSHOP ===============")
    print()

    dictionary_register = {}
    dictionary_check_in = {}

    for workshop in workshops:
        student_count = 0
        student_count2 = 0
        dictionary_register[workshop] = 0
        dictionary_check_in[workshop] = 0

        for student, w in registrations.items():
            if w == workshop:
                student_count += 1
                dictionary_register[workshop] = student_count
    
        for student in checked_in:
            if registrations[student] == workshop:
                student_count2 += 1
                dictionary_check_in[workshop] = student_count2
    
    list_register = list(dictionary_register)
    for workshop in list_register:
        print(f"{workshop} - {dictionary_register[workshop]} registered, {dictionary_check_in[workshop]} checked in")

# function for option 5
# removes a student from check-in list using pop and displays it
def remove_check_in(checked_in):
    if len(checked_in) == 0:
        print("There are no check-ins to remove.")
    else:
        removed_student = checked_in.pop()
        print(f"{removed_student} was removed from check-in.")

# function for option 6
# asks user if they would like to clear check-in list
# clears if they want to and doesn't otherwise
def clear_check_ins(checked_in):
    answer = ((input("Would you like to clear the attendance? (yes/no) ")).lower()).strip()
    valid_answers = ["yes","no"]
    while answer not in valid_answers:
        print("Invalid answer!")
        print()
        answer = ((input("Would you like to clear the attendance? (yes/no) ")).lower()).strip()


    if answer == "yes":
        checked_in.clear()
        print("Check-in list has been cleared.")
    else:
        print("Reset canceled.")

# function to select workshop
def select_workshop(workshops):
    chosen_workshop = (input("Enter workshop number: ")).strip()
        
    workshop_nums = []
    count = 0
    for workshop in workshops:
        count += 1
        workshop_nums.append(str(count))

    while chosen_workshop not in workshop_nums:
        print("Invalid option!")
        print()
        chosen_workshop = (input("Enter workshop number: ")).strip()
    
    return chosen_workshop

# function for option 7
# asks for name of new student, validates whether they are already in registration
# if not, displays workshop and assigns workshop to student's choice of workshop 
# validates student's workshop choice
# adds them to registration with assigned workshop
def register_new_student(registrations, workshops):
    print()
    new_student = ((input("Name of new student: ")).lower()).strip()

    while new_student == "":
        print("Name cannot be empty!")
        print()
        new_student = ((input("Name of new student: ")).lower()).strip()


    registration_names = list(registrations)
    if new_student in registration_names:
        print("This student is already registered.")
    else:
        print()
        view_workshops(workshops)
        print()

        new_workshop = select_workshop(workshops)

        print()
        registrations[new_student] = workshops[int(new_workshop) - 1]
        print(f"{new_student} is registered for {workshops[int(new_workshop) - 1]}.")

# function for option 8 
# asks for student's name, returns back to menu if student not in registration
# asks for new workshop & validates option chosen
# changes student's workshop in registration without affecting anything else like check in
def change_workshop(workshops, registrations):
    print()
    student = ((input("Enter student name: ")).lower()).strip()
    
    while student == "":
        print("Name cannot be empty!")
        print()
        student = ((input("Enter student name: ")).lower()).strip()

    name_registrations = list(registrations)
    if student not in name_registrations:
        print("Student not found.")
    else:
        print(f"Student's current workshop: {registrations[student]}")

        print()
        view_workshops(workshops)
        print()

        new_workshop = select_workshop(workshops)
        
        print()
        registrations[student] = workshops[int(new_workshop) - 1]
        print(f"{student} is now in {workshops[int(new_workshop) - 1]}.")

# function for option 9
# asks user for a workshop to check students that are checked in to it
# validates user's chosen workshop
# uses set interaction to see how many students are checked into chosen workshop
# displays students checked into chosen workshop and message if none are
def view_workshop_check_ins(workshops, checked_in, registrations):
    
    print()
    view_workshops(workshops)
    print()

    chosen_workshop = select_workshop(workshops)

    workshop_register = set()
    for student, workshop in registrations.items():
        if workshop == workshops[int(chosen_workshop) - 1]:
            workshop_register.add(student)
    
    workshop_check_in = checked_in.intersection(workshop_register)
    print()
    if len(workshop_check_in) == 0:
        print(f"No students have checked in for {workshops[int(chosen_workshop) - 1]}.")
    else:
        print(f"=============== {workshops[int(chosen_workshop) - 1]} Check-Ins ===============")
        print()
        print(f"Checked in: {len(workshop_check_in)}")

        # call function to sort list in alphabetical order
        sorted_list = sorted(workshop_check_in)
        for student in sorted_list:
            print(f"- {student}")

# while loop that keeps going back to menu unless 10/exit option is chosen
# calls function for each action by checking what option user chose
while user_choice != "10":

    if user_choice == "1":
        view_workshops(workshops)
    elif user_choice == "2":
        look_up_registration(registrations)
    elif user_choice == "3":
        check_in_student(registrations, checked_in)
    elif user_choice == "4":
        view_attendance_report(checked_in, registrations)
    elif user_choice == "5":
        remove_check_in(checked_in)
    elif user_choice == "6":
        clear_check_ins(checked_in)
    elif user_choice == "7":
        register_new_student(registrations, workshops)
    elif user_choice == "8":
        change_workshop(workshops, registrations)
    elif user_choice == "9":
        view_workshop_check_ins(workshops, checked_in, registrations)
    
    user_choice = display_menu()

print()
print("Thank you for using the program!")
print("Goodbye.")
print()

# 1. A tuple is a good choice for the workshop names because there 
# are a set amount of workshops, the amount won't change. A list would be
# a better choice if the amount of workshops was constantly changing because lists are dynamic.

# 2. When a new student is registered, a new key and value are added to the dictionary.
# When an existing student is moved to a different workshop, only the value
# that is attached to the key which is the student is changed.

# 3. Menu option 4 excluding the extra credit uses set difference in order to 
# get how many students aren't checked in by subtracting the amount checked in from the amount registered.
# Set intersection is used in option 9 to identify which students were checked in for a certain workshop.
# Set intersection makes a new set of the values that are found in both sets.

# 4. .pop() returns a random arbitrary value and removes that value from the sett. 
# It's necessary to check that the set is empty because it'll remove a value, and 
# if the set is empty, there won't be a value for it to remove and the program will crash.

# 5. After using .clear() in option 6, the check-ins set is cleared. 
# The registrations stay the same.