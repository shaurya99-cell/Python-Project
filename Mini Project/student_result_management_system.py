# Shri_gananaya_namah
# Student Result Management System

print("Welcome to Student Result Management System")

# ================= Student Class =================
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def total(self):
        return sum(self.marks)

    def average(self):
        return self.total() / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 80:
            return 'A'
        elif avg >= 60:
            return 'B'
        elif avg >= 40:
            return 'C'
        else:
            return 'F'

    def __str__(self):
        return f"Roll No: {self.roll_no}, Name: {self.name}, Total: {self.total()}, Grade: {self.grade()}"

# ================= Result System Class =================
class ResultSystem:
    def __init__(self):
        self.students = {}

    def add_student(self, name, roll_no, marks):
        self.students[roll_no] = Student(name, roll_no, marks)
        print("Student added successfully.")

    def display_all(self):
        if not self.students:
            print("No student records found.")
        else:
            for student in self.students.values():
                print(student)

    def search_student(self, roll_no):
        student = self.students.get(roll_no)
        if student:
            print(student)
        else:
            print("Student not found.")

    def update_student(self, roll_no, marks):
        if roll_no in self.students:
            self.students[roll_no].marks = marks
            print("Student record updated successfully.")
        else:
            print("Student not found.")

    def delete_student(self, roll_no):
        if roll_no in self.students:
            del self.students[roll_no]
            print("Student record deleted successfully.")
        else:
            print("Student not found.")

# ================= Main Menu =================
system = ResultSystem()

while True:
    print("\n1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter name: ")
        roll = input("Enter roll number: ")
        marks = list(map(int, input("Enter marks separated by space: ").split()))
        system.add_student(name, roll, marks)

    elif choice == '2':
        system.display_all()

    elif choice == '3':
        roll = input("Enter roll number: ")
        system.search_student(roll)

    elif choice == '4':
        roll = input("Enter roll number: ")
        marks = list(map(int, input("Enter new marks: ").split()))
        system.update_student(roll, marks)

    elif choice == '5':
        roll = input("Enter roll number: ")
        system.delete_student(roll)

    elif choice == '6':
        print("Exiting system. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")
        


