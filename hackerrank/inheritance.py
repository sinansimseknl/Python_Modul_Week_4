class Person:
    def __init__(self, firstName: str, lastName: str, idNumber: int) -> None:
        self.firstName = firstName
        self.lastName = lastName
        self.idNumber = idNumber

    def printPerson(self) -> None:
        print(f"Name: {self.lastName}, {self.firstName}")
        print(f"ID: {self.idNumber}")


class Student(Person):
    def __init__(self, firstName: str, lastName: str, idNumber: int, scores: list[int]) -> None:
        super().__init__(firstName, lastName, idNumber)
        self.scores = scores

    def calculate(self) -> str:
        avg = sum(self.scores) / len(self.scores)
        if 90 <= avg <= 100:
            return "O"
        if 80 <= avg < 90:
            return "E"
        if 70 <= avg < 80:
            return "A"
        if 55 <= avg < 70:
            return "P"
        if 40 <= avg < 55:
            return "D"
        return "T"


if __name__ == "__main__":
    line = input().split()
    firstName, lastName, idNum = line[0], line[1], int(line[2])
    _ = int(input())
    scores = list(map(int, input().split()))
    student = Student(firstName, lastName, idNum, scores)
    student.printPerson()
    print("Grade:", student.calculate())