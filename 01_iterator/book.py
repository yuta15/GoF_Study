from dataclasses import dataclass


@dataclass
class Book:
    name: str

    def to_dict(self):
        return {"name": self.name}

    def get_name(self):
        return self.name