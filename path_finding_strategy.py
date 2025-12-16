from abc import ABC, abstractmethod

class PathFindingStrategy(ABC):
    @abstractmethod
    def find_path(self, snake, food, wall):
        pass