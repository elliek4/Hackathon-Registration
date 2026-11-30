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
        user_choice = (input("Enter your choice: ")).strip()
        print()
    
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
def check_in_student(registrations):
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
        print("Student is not found.")

# function for option 4
# uses set difference to get list of students that are not checked in
# displays how many students are registered, checked in, and not checked in
# displays name of students not checked in in alphabetical order
def view_attendance_report(checked_in, registrations):
    names_list = set(registrations)
    difference = names_list.difference(checked_in)
    print()
    print("=============== ATTENDANCE REPORT ===============")
    print()
    print(f"Registered students: {len(names_list)}")
    print(f"Checked in: {len(checked_in)}")
    print(f"Still waiting for: {len(difference)}")
    print()
    
    # list of alphabet & sort into alphabetical order
    difference_list = list(difference)
    sorted_difference = []
    alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    for letter in alphabet:
        for name in range(len(difference_list)):
            if letter == difference_list[name][0]:
                sorted_difference.append(difference_list[name])
    
    # print not checked in students in alphabetical order
    for name in sorted_difference:
        print(f"- {name}")

# f
def remove_check_in(checked_in):
    if len(checked_in) == 0:
        print("")

# while loop that keeps going back to menu unless 10/exit option is chosen
# calls function for each action by checking what option user chose
while user_choice != 10:

    if user_choice == 1:
        view_workshops(workshops)
    elif user_choice == 2:
        look_up_registration(registrations)
    elif user_choice == 3:
        check_in_student(registrations)
    elif user_choice == 4:
        view_attendance_report(checked_in, registrations)
    elif user_choice == 5:
        print("option 5")
    elif user_choice == 6:
        print("option 6")
    elif user_choice == 7:
        print("option 7")
    elif user_choice == 8:
        print("option 8")
    elif user_choice == 9:
        print("option 9")
    
    user_choice = display_menu()