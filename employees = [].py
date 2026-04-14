employees = []

def add_employee():
    name = input("Enter name: ")
    emp_id = input("Enter ID: ")
    employees.append({"name": name, "id": emp_id})
    print("Employee added!\n")

def view_employees():
    if not employees:
        print("No employees found.\n")a
        return
    
    for emp in employees:
        print(emp)
    print()

def search_employee():
    emp_id = input("Enter ID: ")
    found = False
    
    for emp in employees:
        if emp["id"] == emp_id:
            print(emp)
            found = True
    
    if not found:
        print("Employee not found.\n")

while True:
    print("1.Add 2.View 3.Search 4.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.\n")