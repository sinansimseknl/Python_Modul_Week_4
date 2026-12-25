class School:
    def __init__(self, name: str) -> None:
        self.name = name
        self.students: list[str] = []
        self.teachers: list[str] = []

    def add_student(self, student_name: str) -> None:
        self.students.append(student_name)

    def add_teacher(self, teacher_name: str) -> None:
        self.teachers.append(teacher_name)

    def show_info(self) -> None:
        print(f"School: {self.name}")
        print("Teachers:", ", ".join(self.teachers) if self.teachers else "None")
        print("Students:", ", ".join(self.students) if self.students else "None")


if __name__ == "__main__":
    school = School("Apis Academy")
    school.add_teacher("Mr. Jansen")
    school.add_student("Sinan")
    school.add_student("Elif")
    school.show_info()