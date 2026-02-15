employee_list = []

def add_employee(name, age, entry_year):
    employee = {"name": name, "age": age, "entry_year": entry_year}
    employee_list.append(employee)
    
def remove_employee(name):
    for employee in employee_list:
        if employee["name"] == name:
            employee_list.remove(employee)
            print(f"An employee has been removed: {employee}")
            return
    else:
        print("This employee has not been found.")

def list_employees():
    if (len(employee_list)) == 0:
        print("The list is empty")
    else:
        print("---Employee list:...")
        for employee in employee_list:
            print(f"Name: {employee['name']} | Age: {employee['age']} | Entry year: {employee['entry_year']}")
        

if __name__ == "__main__":
    
    print("---Welcome to the employee system")
    while True:
        try:
            choice = int(input("Enter 1 to add an employee, 2 to remove them, 3 to see the list of employees or 4 to exit the system: "))
            if choice == 1:
                name_1 = input("Enter the name of the employee that will be added: ")
                age_1 = int(input("Enter the age of the employee that will be added: "))
                entry_1 = int(input("Enter the entry year of the employee that will be added: "))

                add_employee(name_1, age_1, entry_1)
                print(f"A new employee has been added: Name: {name_1} Age: {age_1} Entry year: {entry_1}")

            elif choice == 2:
                target_name = input("Enter the name of the employee that will be removed: ")
                remove_employee(target_name)

            elif choice == 3:
                list_employees()

            elif choice == 4:
                print("You chose to exit the system. Good bye.")
                break
            else:
                print("Invalid option. Your answer must be 1, 2, 3 or 4")
        
        except ValueError:
            print("Please enter a valid answer.")
            
    