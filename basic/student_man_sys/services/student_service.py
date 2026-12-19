from models.student import Student
from services.marks_service import MarksService


class StudentService:

    def __init__(self, repository):
        self.repository = repository # StudentService has a StudentRepository object. This is composition/dependency injection.
        self.students = repository.load_all() # Loads previously registered students when the service is initialized.

    def register_student(self, name, age, roll_no, marks):

        for student in self.students:
            if student.roll_no == roll_no:
                print("Roll number already registered!")
                return

        if len(marks) != len(Student.SUBJECTS):
            print("Exactly five subjects are required.")
            return

        if any(
            subject not in Student.SUBJECTS
            or not isinstance(mark, (int, float))
            or isinstance(mark, bool)
            or not 0 <= mark <= 100
            for subject, mark in marks.items()
        ):
            print("Invalid subject or marks.")
            return

        if set(marks.keys()) != set(Student.SUBJECTS):
            print("All five required subjects must be entered.")
            return

        student = Student(name, age, roll_no, marks)

        self.students.append(student)

        self.repository.save_all(self.students)

        print("Student registered successfully!")

    def display_all_students(self):

        if not self.students:
            print("No students registered.")
            return

        for student in self.students:
            print(student)

    def display_result(self, roll_no):

        for student in self.students:

            if student.roll_no == roll_no:
                MarksService.display_result(student)
                return

        print("Student not found.")