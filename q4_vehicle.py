class Vehicle:
    def __init__(self, brand: str, model: str, year: int) -> None:
        self.brand = brand
        self.model = model
        self.year = year

    def describe(self) -> str:
        return f"{self.year} {self.brand} {self.model}"


class OffRoadVehicle(Vehicle):
    def __init__(self, brand: str, model: str, year: int, drive_mode: str = "4WD") -> None:
        super().__init__(brand, model, year)
        self.drive_mode = drive_mode

    def describe(self) -> str:
        return f"{super().describe()} [Off-Road, {self.drive_mode}]"


class SportsCar(Vehicle):
    def __init__(self, brand: str, model: str, year: int, top_speed_kmh: int) -> None:
        super().__init__(brand, model, year)
        self.top_speed_kmh = top_speed_kmh

    def describe(self) -> str:
        return f"{super().describe()} [Sports Car, {self.top_speed_kmh} km/h]"


if __name__ == "__main__":
    off_road = OffRoadVehicle("Toyota", "Land Cruiser", 2024, "AWD Lock")
    sports = SportsCar("Porsche", "911", 2025, 310)
    print(off_road.describe())
    print(sports.describe())