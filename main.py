import json 
from abc import ABC, abstractmethod
from pathlib import Path

database = "school_data.json"
data = {"students": [], "teachers": []}


if Path(database).exists():
    with open(database, "r") as f:
        content = f.read()
        if content: 
            data = json.loads(content)

def save():
    with open(database, "w") as f:
        json.dump(data, f, indent=4)

def add_grades():
    roll_no = input("Enter roll number: ")
    subject = input("Enter subject: ")
    
    try:
        marks = float(input("Enter marks: "))
    except ValueError:
        print("Invalid input. Marks must be a number.")
        return

    for i in data["students"]:
        if i["roll_no"] == roll_no:
            i['grades'][subject] = marks
            save()
            print("Grade added successfully!\n")
            return
        
    print("Error: Student not found with that roll number.\n")


class Person(ABC):
    @abstractmethod
    def get_roles(self):
        pass

    @abstractmethod
    def show_details(self):
        pass

    @abstractmethod
    def register(self):
        pass

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email
    

class Teacher(Person):
    def get_roles(self):
        return "Teacher"
        
    
    def show_details(self):
        emp_id = input("Enter employee ID: ")
        for i in data["teachers"]:
            if i["emp_id"] == emp_id:
                print(f"\nName          : {i['name']}")
                print(f"Employee ID   : {i['emp_id']}")
                print(f"Subject       : {i['subject']}")
                print(f"Email         : {i['email']}\n")
                return
        print("Error: Teacher not found.\n")

    def register(self):
        name = input("Please enter your name: ")
        age = input("Please enter your age: ")
        contact = input("Please enter your phone number: ")
        emp_id = input("Please tell your employee id: ")
        email = input("Please enter your email: ")
        subject = input("Please enter your subject: ")
        
        if not Person.validate_email(email): 
            print("Invalid Email")
            return
            
        for i in data["teachers"]:
            if i["emp_id"] == emp_id:
                print("Invalid ID, teacher already exists.")
                return
        
        data["teachers"].append({
            "name": name,
            "age": age,
            "contact": contact,
            "subject": subject,
            "emp_id": emp_id,
            "email": email
        })    
        save()
        print(f"Teacher {name} registered successfully!\n")
        

class Student(Person):
    def get_roles(self):
        return "student"

   
    def show_details(self):
        roll_no = input("Enter roll number: ")
        for i in data["students"]:
            if i["roll_no"] == roll_no:
                grades = i["grades"]
                avg = sum(grades.values()) / len(grades) if grades else 0

                print(f"\nName          : {i['name']}")
                print(f"Roll number   : {i['roll_no']}")
                print(f"Grades        : {i['grades']}")
                print(f"Average       : {avg:.2f}")
                print(f"Email         : {i['email']}\n")
                return
        print("Error: Student not found.\n")

    def register(self):
        name = input("Please enter your name: ")
        age = input("Please enter your age: ")
        contact = input("Please enter your phone number: ")
        roll_no = input("Please tell your roll number: ")
        email = input("Please enter your email: ")
      
        if not Person.validate_email(email): 
            print("Invalid Email")
            return
    
        for i in data["students"]:
            if i["roll_no"] == roll_no:
                print("Invalid roll number, student already exists.")
                return

        data["students"].append({
            "name": name,
            "age": age,
            "contact": contact,
            "roll_no": roll_no,
            "email": email,
            "grades": {} 
        })    
        
        save()
        print(f"Student {name} registered successfully!\n")



stud = Student()
tech = Teacher()

print("Press 1 to register a student")
print("Press 2 to register a teacher")
print("Press 3 to add grades")
print("Press 4 for teacher's details")
print("Press 5 for student's details")

try:
    option = int(input("Enter your option: "))
except ValueError:
    print("Please enter a valid number.")
    exit()


if option == 1:
    stud.register()
elif option == 2:
    tech.register()
elif option == 3: 
    add_grades()
elif option == 4:
    tech.show_details()  
elif option == 5:
    stud.show_details()  
else:
    print("Invalid option selected.")