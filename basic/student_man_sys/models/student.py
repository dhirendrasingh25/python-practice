from models.person import Person


class Student(Person): #Inheritance from Person class

    SUBJECTS = [
        "Python",
        "Java",
        "DBMS",
        "Computer Networks",
        "Operating Systems"
    ]

    def __init__(self, name, age, roll_no, marks):
        super().__init__(name, age) #Parent initialization

        self.__roll_no = roll_no
        self.__marks = marks

    @property #Getter
    def roll_no(self):
        return self.__roll_no

    @property
    def marks(self):
        return self.__marks.copy()

    def display_details(self): #Method overriding
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Roll Number:", self.__roll_no)

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "roll_no": self.__roll_no,
            "marks": self.__marks
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["name"],
            data["age"],
            data["roll_no"],
            data["marks"]
        )

    def __str__(self):
        return f"Student({self.name}, Roll No: {self.__roll_no})"