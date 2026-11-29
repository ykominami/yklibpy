class Counterx:
    def __init__(self, initial_value: int = 0, max_value: int | None = None) -> None:
        self.value = initial_value
        self.max_value = max_value

    def increment(self) -> int:
        self.value += 1
        return self.value

    def get_value(self) -> int:
        return self.value

    def can_increment(self) -> bool:
        if self.max_value is None:
            return True
        return self.value < self.max_value
