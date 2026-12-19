import json
from pathlib import Path #so the data file can be found relative to the project rather than depending on the terminal's current directory.

from models.student import Student


class StudentRepository:

    def __init__(self):
        self.file_path = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "students.json"
        )

        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.file_path.exists():
            self.save_all([])

    def save_all(self, students):

        data = []

        for student in students:
            data.append(student.to_dict())

        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=4) # Converts Python data into JSON and writes it into a file.

    def load_all(self):

        with open(self.file_path, "r") as file:
            data = json.load(file) # Reads JSON and converts it into Python objects, such as lists and dictionaries.

        students = []

        for item in data:
            student = Student.from_dict(item) # When we load a record, JSON gives us a dictionary.
            students.append(student)

        return students