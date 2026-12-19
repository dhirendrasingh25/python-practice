from storage.student_repository import StudentRepository
from services.student_service import StudentService
#Python doesn't require a Main class.
#

class Main:

    def __init__(self):
        self.repository = StudentRepository()

        self.student_service = StudentService(
            self.repository
        )

    def register_student(self):

        print("\n--- Student Registration ---")

        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        roll_no = int(input("Enter roll number: "))

        marks = {}

        subjects = [
            "Python",
            "Java",
            "DBMS",
            "Computer Networks",
            "Operating Systems"
        ]

        for subject in subjects:

            mark = float(
                input(f"Enter marks for {subject}: ")
            )

            marks[subject] = mark

        self.student_service.register_student(
            name,
            age,
            roll_no,
            marks
        )

    def display_students(self):

        self.student_service.display_all_students()

    def display_result(self):

        roll_no = int(input("Enter roll number: "))

        self.student_service.display_result(roll_no)

    def run(self):

        while True:

            print("\n===== STUDENT MANAGEMENT SYSTEM =====")

            print("1. Register Student")
            print("2. Display All Students")
            print("3. Display Student Result")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.register_student()

            elif choice == "2":
                self.display_students()

            elif choice == "3":
                self.display_result()

            elif choice == "4":
                print("Exiting application...")
                break

            else:
                print("Invalid choice!")


if __name__ == "__main__":

    app = Main()

    app.run()
    
    
#    Execution happens as follows:
# 1. Python executes main.py.
# 2. It checks whether __name__ equals "__main__".
# 3. It creates a Main object.
# 4. Main.__init__() initializes the repository and service.
# 5. app.run() starts the menu.
# 6. The menu calls the appropriate methods.