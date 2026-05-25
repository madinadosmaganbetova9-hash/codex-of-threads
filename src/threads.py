from __future__ import annotations


class Thread:
    def __init__(self, name: str, frequency: float, stability: float):
        self.__name = name
        self.frequency = frequency
        self.stability = stability

    @property
    def name(self):
        return self.__name

    @property
    def frequency(self):
        return self.__frequency

    @frequency.setter
    def frequency(self, value):
        if not (0.1 <= value <= 999.9):
            raise ValueError("Frequency must be between 0.1 and 999.9")
        self.__frequency = value

    @property
    def stability(self):
        return self.__stability

    @stability.setter
    def stability(self, value):
        if not (0.0 <= value <= 1.0):
            raise ValueError("Stability must be between 0.0 and 1.0")
        self.__stability = value

    def resonate(self, other: "Thread"):
        return (
            self.frequency * self.stability +
            other.frequency * other.stability
        )

    def __add__(self, other: "Thread"):
        return Thread(
            f"{self.name}-{other.name}",
            (self.frequency + other.frequency) / 2,
            (self.stability + other.stability) / 2
        )

    def __repr__(self):
        return f"Thread({self.name}, {self.frequency}, {self.stability})"

    def __str__(self):
        return f"{self.name}: freq={self.frequency}, stab={self.stability}"


class EnergyThread(Thread):
    def __init__(self, name, frequency, stability, power):
        super().__init__(name, frequency, stability)
        self.power = power

    def resonate(self, other):
        return super().resonate(other) + self.power


class FormThread(Thread):
    def __init__(self, name, frequency, stability, shape):
        super().__init__(name, frequency, stability)
        self.shape = shape

    def resonate(self, other):
        return super().resonate(other) * 1.1


class TimeThread(Thread):
    def __init__(self, name, frequency, stability, flow):
        super().__init__(name, frequency, stability)
        self.flow = flow

    def resonate(self, other):
        return super().resonate(other) - self.flow