from abc import ABC, abstractmethod


class Display(ABC):
    def __init__(self, string) -> None:
        super().__init__()
        self.string = string

    @abstractmethod
    def open(self):...

    @abstractmethod
    def print2(self):...

    @abstractmethod
    def close(self):...

    def display(self):
        self.open()
        i = 0
        while i < 5:
            self.print2()
            i += 1
        self.close()