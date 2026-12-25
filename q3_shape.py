class Shape:
    def area(self) -> float:
        raise NotImplementedError("Subclasses must implement area()")

    def perimeter(self) -> float:
        raise NotImplementedError("Subclasses must implement perimeter()")


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


class Square(Rectangle):
    def __init__(self, side: float) -> None:
        super().__init__(side, side)


if __name__ == "__main__":
    rect = Rectangle(4, 6)
    sq = Square(5)
    print(f"Rectangle -> area: {rect.area()}, perimeter: {rect.perimeter()}")
    print(f"Square    -> area: {sq.area()}, perimeter: {sq.perimeter()}")