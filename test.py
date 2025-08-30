from copy import deepcopy

class Name:
    def __init__(self, name) -> None:
        self.name: str = name

    def generate_copy(self):
        return deepcopy(self)