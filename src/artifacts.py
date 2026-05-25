from abc import ABC, abstractmethod


class Artifact(ABC):
    def __init__(self, durability):
        self.__durability = durability

    @property
    def durability(self):
        return self.__durability

    def reduce_durability(self, amount):
        self.__durability -= amount

    @abstractmethod
    def activate(self, thread):
        pass


class CrystalCore(Artifact):
    def __init__(self):
        super().__init__(100)

    def activate(self, thread):
        self.reduce_durability(2)
        return thread.frequency * 1.5

    def __str__(self):
        return f"CrystalCore durability={self.durability}"


class RuneMatrix(Artifact):
    def __init__(self, capacity):
        super().__init__(150)
        self.capacity = capacity
        self.storage = []

    def store(self, thread):
        if len(self.storage) < self.capacity:
            self.storage.append(thread)

    def activate(self, thread=None):
        total = 0
        for t in self.storage:
            total += t.frequency * t.stability
        return total

    def __str__(self):
        return f"RuneMatrix durability={self.durability}"