| File or folder | Responsibility |
| --- | --- |
| `main.py` | Entry point for the application. |
| `models/` | Contains classes that represent application entities. |
| `person.py` | Defines the base `Person` class. |
| `student.py` | Defines the `Student` class. |
| `services/` | Contains the application's business logic. |
| `marks_service.py` | Calculates totals, percentages, and grades. |
| `student_service.py` | Handles student registration and result operations. |
| `storage/` | Handles persistent data storage. |
| `student_repository.py` | Reads and writes student records in JSON format. |
| `data/` | Stores application data files. |
| `__init__.py` | Marks a directory as a regular Python package. |

Notice that we are separating responsibilities.
- Student stores student information.
- MarksService calculates marks.
- StudentService coordinates operations.
- StudentRepository handles saving and loading.
- Main runs the application.