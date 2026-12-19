class MarksService:

    @staticmethod
    def calculate_total(marks):
        return sum(marks.values())

    @staticmethod
    def calculate_percentage(marks):
        total = sum(marks.values())
        maximum = len(marks) * 100

        return (total / maximum) * 100

    @staticmethod
    def calculate_grade(percentage):

        if percentage >= 90:
            return "A"

        elif percentage >= 75:
            return "B"

        elif percentage >= 60:
            return "C"

        elif percentage >= 40:
            return "D"

        else:
            return "F"

    @staticmethod
    def display_result(student):

        marks = student.marks

        total = MarksService.calculate_total(marks)
        percentage = MarksService.calculate_percentage(marks)
        grade = MarksService.calculate_grade(percentage)

        print("\n--------- STUDENT RESULT ---------")

        student.display_details()

        for subject, mark in marks.items():
            print(subject, ":", mark)

        print("Total Marks:", total, "/", len(marks) * 100)
        print("Percentage:", round(percentage, 2), "%")
        print("Grade:", grade)

        print("----------------------------------")