import json

class Student:
    def __init__(self, student_id, last_name, first_name, middle_name,
                 dob, address, phone, faculty, course, group, gpa):
        self.student_id = student_id
        self.last_name = last_name
        self.first_name = first_name
        self.middle_name = middle_name
        self.dob = dob
        self.address = address
        self.phone = phone
        self.faculty = faculty
        self.course = course
        self.group = group
        self.gpa = gpa

    def calculate_scholarship(self):
        if self.gpa >= 4.5:
            return 7000.0
        elif self.gpa >= 3.5:
            return 4000.0
        elif self.gpa >= 2.5:
            return 2000.0
        return 0.0

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        return cls(**data)

    def __str__(self):
        return f"{self.last_name} {self.first_name} ({self.group}, {self.faculty})"

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def export_to_json(self, filename):
        data = [s.to_dict() for s in self.students]
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"Данные экспортированы в {filename}")

    def import_from_json(self, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        self.students = [Student.from_dict(d) for d in data]
        print(f"Данные импортированы из {filename}")

    def get_by_faculty(self, faculty):
        return [s for s in self.students if s.faculty == faculty]

    def get_by_faculty_and_course(self):
        grouped = {}
        for s in self.students:
            key = f"{s.faculty} - {s.course} курс"
            grouped.setdefault(key, []).append(s)
        return grouped

    def get_born_after_year(self, year):
        return [s for s in self.students if int(s.dob.split('-')[0]) > year]

    def get_by_group(self, group):
        return [s for s in self.students if s.group == group]

manager = StudentManager()

students_data = [
    Student(1, "Коломыцев", "Дмитрий", "Олегович", "2004-05-15", "ул. Ленина 1", "89001112233", "ИВТ", 2, "ИВТ-21", 4.6),
    Student(2, "Эрдниев", "Максим", "Очирович", "2005-11-20", "ул. Мира 5", "89004445566", "ИВТ", 1, "ИВТ-22", 3.8),
    Student(3, "Абдрахманов", "Радик", "Фаилович", "2003-02-10", "пр. Мира 10", "89007778899", "Экономика", 3, "ЭК-19", 4.2),
    Student(4, "Тюренков", "Руслан", "Владимирович", "2006-08-30", "ул. Садовая 2", "89001234567", "ИВТ", 1, "ИВТ-22", 2.9)
]

for s in students_data:
    manager.add_student(s)

manager.export_to_json("students.json")

print("\n--- a) Студенты факультета ИВТ ---")
for s in manager.get_by_faculty("ИВТ"):
    print(f" - {s} | Стипендия: {s.calculate_scholarship()} руб.")

print("\n--- b) Студенты по факультетам и курсам ---")
for key, group in manager.get_by_faculty_and_course().items():
    print(f"{key}: {[str(s) for s in group]}")

print("\n--- c) Студенты, родившиеся после 2004 года ---")
for s in manager.get_born_after_year(2004):
    print(f" - {s.last_name} {s.first_name} ({s.dob})")

print("\n--- d) Студенты группы ИВТ-22 ---")
for s in manager.get_by_group("ИВТ-22"):
    print(f" - {s}")

print("\n--- Импорт из JSON ---")
new_manager = StudentManager()
new_manager.import_from_json("students.json")
print(f"Загружено студентов: {len(new_manager.students)}")